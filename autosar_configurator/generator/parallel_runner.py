"""Multi-process parallel code generation runner (Stage 3).

Breaks CPython's GIL during full-project ``Generate All`` by running independent
EB-template module generations across a ``spawn`` :class:`ProcessPoolExecutor`.

Design notes:
- Uses ``multiprocessing.get_context("spawn")`` so it is 100% safe on macOS
  after Qt/AppKit (PySide6) initialization as well as on Windows and Linux.
- Serializes the read-only ``(all_configs, shared_eb_context, ecu_resources)``
  payload ONCE to a temporary file; each worker process loads it once inside
  its ``initializer`` instead of re-sending 40+ MB over pipes per task.
- Schedules modules in LPT (Longest Processing Time First) order so heavy
  modules (e.g. ``Dem``, ``Com``, ``Port``, ``Dma``) start immediately and do
  not become a tail bottleneck.
"""
from __future__ import annotations

import json
import logging
import math
import multiprocessing
import os
import pickle
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

logger = logging.getLogger(__name__)

# Target upper bound for total worker-process memory footprint (bytes).
_DEFAULT_WORKER_MEMORY_BUDGET_BYTES = 768 * 1024 * 1024
# Conservative lower bound for a spawned Python + AUTOSAR worker process RSS.
_MIN_WORKER_RSS_BYTES = 96 * 1024 * 1024
# Typical heap expansion factor from pickled all_configs to live Python + SymbolTable objects.
_PAYLOAD_TO_RSS_MULTIPLIER = 8

# Heavy modules known to dominate critical path; prioritized for LPT scheduling.
_HEAVY_MODULE_WEIGHTS: Dict[str, int] = {
    "Dem": 1000,
    "Com": 950,
    "Port": 850,
    "Rte": 800,
    "Dma": 750,
    "MemMap": 650,
    "Mcu": 600,
    "PduR": 580,
    "BswM": 550,
    "Os": 520,
    "Dcm": 480,
    "CanIf": 450,
    "Icu": 400,
    "Spi": 380,
    "Adc": 360,
    "Pwm": 350,
    "NvM": 340,
    "EcuM": 320,
    "ComM": 300,
}

# Worker-process globals initialized once per process via _worker_init.
_WORKER_ALL_CONFIGS: Dict[str, Any] = {}
_WORKER_SHARED_EB: Optional[Tuple[Any, Any]] = None
_WORKER_ECU_RESOURCES: Optional[Dict[str, Any]] = None


@dataclass(frozen=True)
class ModuleTaskSpec:
    """Picklable description of one module's code generation task."""

    name: str
    out_path: str
    variant_name: Optional[str] = None
    variant_overrides: Optional[Dict[str, Any]] = None
    project_variants: Optional[List[str]] = None
    project_template_dir: Optional[str] = None
    package_template_dir: Optional[str] = None
    selected_chip: Optional[str] = None
    project_root: Optional[str] = None
    flat: bool = False
    package_dir_name: Optional[str] = None
    appl_source_dir: Optional[str] = None
    use_shared_eb: bool = True
    estimated_cost: int = 0


@dataclass(frozen=True)
class ModuleGenOutcome:
    """Result returned by a worker process for one module."""

    name: str
    status: str  # "GEN" | "SKIP" | "FAIL"
    detail: str = ""
    duration_s: float = 0.0
    memmap_batch_generated: bool = False
    logs: Tuple[Tuple[int, str, str], ...] = ()  # (levelno, logger_name, message)
    cached: bool = False


class _TaskLogCollector(logging.Handler):
    """Lightweight handler capturing child-process WARNING+ logs for parent replay."""

    def __init__(self, level: int = logging.WARNING) -> None:
        super().__init__(level=level)
        self.records: List[Tuple[int, str, str]] = []

    def emit(self, record: logging.LogRecord) -> None:
        try:
            self.records.append((record.levelno, record.name, record.getMessage()))
        except Exception:
            pass


def estimate_module_cost(
    name: str,
    configuration: Any = None,
    template_dirs: Sequence[Optional[Path]] = (),
) -> int:
    """Estimate relative generation cost for LPT (Longest Processing Time) ordering."""
    score = _HEAVY_MODULE_WEIGHTS.get(name, 100)
    if configuration is not None:
        containers = getattr(configuration, "containers", None) or []
        score += min(300, len(containers) * 5)
    for d in template_dirs:
        if d is None:
            continue
        p = Path(d)
        if not p.is_dir():
            continue
        try:
            # Check module subdir if d is project templates root
            mod_sub = p / name
            scan_dir = mod_sub if mod_sub.is_dir() else p
            total_kb = sum(
                f.stat().st_size for f in scan_dir.rglob("*") if f.is_file()
            ) // 1024
            score += min(500, total_kb)
        except OSError:
            pass
    return score


def default_worker_count(
    task_count: int,
    *,
    task_costs: Sequence[int] = (),
    payload_bytes: int = 0,
    memory_budget_bytes: int = _DEFAULT_WORKER_MEMORY_BUDGET_BYTES,
) -> int:
    """Pick a balanced worker count leaving headroom for the UI thread.

    Bounds worker count by:
    1. CPU headroom (caps at 6 on high-core hosts to avoid cache/thermal thrashing
       when one or two heavy modules dominate the critical path).
    2. LPT makespan bound ``ceil(sum(costs) / max(costs))`` so extra workers that
       cannot shorten the critical path do not waste RAM or spawn time.
    3. Memory budget bound based on serialized payload size so large projects do
       not over-allocate RSS across spawned processes.
    """
    if task_count <= 0:
        return 1
    cpus = os.cpu_count() or 4
    if cpus <= 2:
        max_pool = 1
    elif cpus <= 4:
        max_pool = cpus - 1
    else:
        max_pool = min(6, cpus - 2)

    workers = min(task_count, max_pool)

    if task_costs:
        positive = [c for c in task_costs if c > 0]
        if positive:
            max_cost = max(positive)
            total_cost = sum(positive)
            makespan_bound = max(1, math.ceil(total_cost / max_cost))
            workers = min(workers, makespan_bound)

    if payload_bytes > 0 and memory_budget_bytes > 0:
        est_worker_rss = max(_MIN_WORKER_RSS_BYTES, payload_bytes * _PAYLOAD_TO_RSS_MULTIPLIER)
        mem_bound = max(1, memory_budget_bytes // est_worker_rss)
        # Keep at least 2 workers when CPU and task count allow, unless single worker requested
        if max_pool >= 2 and task_count >= 4:
            mem_bound = max(2, mem_bound)
        workers = min(workers, mem_bound)

    return max(1, workers)


def _worker_init(payload_path: str) -> None:
    """Load shared project payload once per spawned worker process."""
    global _WORKER_ALL_CONFIGS, _WORKER_SHARED_EB, _WORKER_ECU_RESOURCES
    with open(payload_path, "rb") as f:
        payload = pickle.load(f)
    _WORKER_ALL_CONFIGS = payload["all_configs"]
    _WORKER_ECU_RESOURCES = payload["ecu_resources"]
    build_args = payload.get("shared_eb_build_args")
    if build_args is not None and _WORKER_ALL_CONFIGS:
        # Build the shared EB SymbolTable locally in parallel across workers instead
        # of serializing/deserializing a 35+ MB SymbolTable graph through disk.
        from .eb_template_engine import build_shared_eb_symbol_table

        _WORKER_SHARED_EB = build_shared_eb_symbol_table(
            _WORKER_ALL_CONFIGS,
            active_variant=build_args.get("active_variant"),
            project_variants=build_args.get("project_variants"),
            ecu_resources=_WORKER_ECU_RESOURCES,
            template_module_names=build_args.get("template_module_names"),
            strict=bool(build_args.get("strict", False)),
        )
    else:
        _WORKER_SHARED_EB = payload.get("shared_eb_context")


def _run_module_task(spec: ModuleTaskSpec) -> ModuleGenOutcome:
    """Execute CodeGenerator.generate_all() for a single module inside a worker."""
    t0 = time.perf_counter()
    collector = _TaskLogCollector(level=logging.WARNING)
    pkg_logger = logging.getLogger("autosar_configurator")
    orig_propagate = pkg_logger.propagate
    pkg_logger.addHandler(collector)
    pkg_logger.propagate = False
    try:
        from .generator import CodeGenerator

        entry = _WORKER_ALL_CONFIGS.get(spec.name)
        if entry is None:
            return ModuleGenOutcome(
                name=spec.name,
                status="SKIP",
                detail="No Config",
                duration_s=time.perf_counter() - t0,
                logs=tuple(collector.records),
            )
        module_def, configuration = entry
        shared_ctx = _WORKER_SHARED_EB if (spec.use_shared_eb and not spec.variant_overrides) else None

        generator = CodeGenerator(
            module_def,
            configuration,
            project_template_dir=Path(spec.project_template_dir) if spec.project_template_dir else None,
            package_template_dir=Path(spec.package_template_dir) if spec.package_template_dir else None,
            variant_overrides=spec.variant_overrides or {},
            variant_name=spec.variant_name,
            project_variants=spec.project_variants,
            all_configurations=_WORKER_ALL_CONFIGS,
            selected_chip=spec.selected_chip,
            ecu_resources=_WORKER_ECU_RESOURCES,
            project_root=Path(spec.project_root) if spec.project_root else None,
            package_dir_name=spec.package_dir_name,
            appl_source_dir=Path(spec.appl_source_dir) if spec.appl_source_dir else None,
            shared_eb_context=shared_ctx,
        )
        variant_to_use = spec.variant_name if spec.variant_name else "Default"
        generated = generator.generate_all(
            Path(spec.out_path),
            force=False,
            variant=variant_to_use,
            flat=spec.flat,
        )
        dt = time.perf_counter() - t0
        captured_logs = tuple(collector.records)
        if generated:
            return ModuleGenOutcome(
                name=spec.name,
                status="GEN",
                detail="cached" if generator.last_status == "cached" else "",
                duration_s=dt,
                memmap_batch_generated=bool(getattr(generator, "memmap_batch_generated", False)),
                logs=captured_logs,
                cached=(generator.last_status == "cached"),
            )
        if generator.last_status == "skipped":
            return ModuleGenOutcome(
                name=spec.name,
                status="SKIP",
                detail="no templates found",
                duration_s=dt,
                logs=captured_logs,
            )
        return ModuleGenOutcome(
            name=spec.name,
            status="FAIL",
            detail=generator.last_error or "generation failed (see log)",
            duration_s=dt,
            logs=captured_logs,
        )
    except Exception as exc:
        logger.exception("Parallel worker failed for module %s", spec.name)
        return ModuleGenOutcome(
            name=spec.name,
            status="FAIL",
            detail=str(exc),
            duration_s=time.perf_counter() - t0,
            logs=tuple(collector.records),
        )
    finally:
        pkg_logger.removeHandler(collector)
        pkg_logger.propagate = orig_propagate


def _replay_worker_logs(outcome: ModuleGenOutcome) -> None:
    """Replay WARNING+ log records captured in a worker process into parent logging."""
    for levelno, logger_name, message in outcome.logs:
        try:
            logging.getLogger(logger_name).log(levelno, "%s", message)
        except Exception:
            pass


def _run_module_group(specs: Sequence[ModuleTaskSpec]) -> List[ModuleGenOutcome]:
    """Execute one or more tasks sequentially (used to serialize shared output dirs)."""
    return [_run_module_task(spec) for spec in specs]


def _collect_task_output_targets(
    spec: ModuleTaskSpec,
    all_configs: Dict[str, Any],
) -> List[str]:
    """Collect normalized output directory/file keys that ``spec`` may write to.

    Includes:
    1. The default module output directory ``(out_path, module_def.short_name)``.
    2. Any explicit output targets declared in ``outputs.json`` inside the
       module's overlay or package template directories so two distinct modules
       targeting the same directory/file never race concurrently.
    """
    entry = all_configs.get(spec.name)
    def_name = (
        getattr(entry[0], "short_name", None) or spec.name
        if entry is not None
        else spec.name
    )
    out_root = Path(spec.out_path)
    base_dir = out_root if spec.flat else (out_root / def_name)
    keys: List[str] = [f"dir:{str(base_dir).lower()}"]

    # Inspect outputs.json if present in overlay or package template dirs
    candidate_dirs: List[Path] = []
    if spec.project_template_dir:
        pt = Path(spec.project_template_dir)
        for sub in (spec.package_dir_name, spec.name, def_name):
            if sub:
                cand = pt / sub
                if cand.is_dir():
                    candidate_dirs.append(cand)
    if spec.package_template_dir:
        pkg = Path(spec.package_template_dir)
        if pkg.is_dir():
            candidate_dirs.append(pkg)

    seen_manifests = set()
    for tdir in candidate_dirs:
        manifest = tdir / "outputs.json"
        if not manifest.is_file():
            continue
        mkey = str(manifest.resolve())
        if mkey in seen_manifests:
            continue
        seen_manifests.add(mkey)
        try:
            data = json.loads(manifest.read_text(encoding="utf-8"))
        except Exception:
            continue
        items = data.get("outputs", []) if isinstance(data, dict) else (data if isinstance(data, list) else [])
        for item in items:
            if not isinstance(item, dict):
                continue
            out_rel = item.get("output") or item.get("target") or item.get("path")
            if not isinstance(out_rel, str) or not out_rel.strip():
                continue
            # Resolve relative to base_dir (or out_root if starting with ../)
            resolved = (base_dir / out_rel).resolve()
            keys.append(f"file:{str(resolved).lower()}")
            if not spec.flat:
                keys.append(f"dir:{str(resolved.parent).lower()}")
    return keys


def _group_tasks_by_output_dir(
    tasks: Sequence[ModuleTaskSpec],
    all_configs: Dict[str, Any],
) -> List[List[ModuleTaskSpec]]:
    """Group tasks that share ANY output directory or declared ``outputs.json`` target.

    Uses Union-Find over output keys while preserving original relative order
    within each group to prevent concurrent writes and non-deterministic
    case-insensitive directory creation (e.g. ``Wdg`` + ``Wdg_001``, or two
    modules whose ``outputs.json`` writes into the same directory/file).
    """
    n = len(tasks)
    if n <= 1:
        return [list(tasks)] if n == 1 else []

    parent = list(range(n))

    def _find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def _union(a: int, b: int) -> None:
        ra, rb = _find(a), _find(b)
        if ra != rb:
            if ra < rb:
                parent[rb] = ra
            else:
                parent[ra] = rb

    key_owner: Dict[str, int] = {}
    for idx, spec in enumerate(tasks):
        for key in _collect_task_output_targets(spec, all_configs):
            if spec.flat and key == f"dir:{str(Path(spec.out_path)).lower()}":
                # In flat layout all modules share the top-level gen root;
                # only merge flat tasks on module-def name or explicit file collisions.
                entry = all_configs.get(spec.name)
                def_name = (
                    getattr(entry[0], "short_name", None) or spec.name
                    if entry is not None
                    else spec.name
                )
                key = f"flatdef:{str(Path(spec.out_path)).lower()}:{def_name.lower()}"
            prev = key_owner.get(key)
            if prev is None:
                key_owner[key] = idx
            else:
                _union(prev, idx)

    grouped_map: Dict[int, List[ModuleTaskSpec]] = {}
    for idx, spec in enumerate(tasks):
        grouped_map.setdefault(_find(idx), []).append(spec)
    return list(grouped_map.values())


def run_parallel_generation(
    tasks: Sequence[ModuleTaskSpec],
    all_configs: Dict[str, Any],
    *,
    shared_eb_context: Optional[Tuple[Any, Any]] = None,
    shared_eb_build_args: Optional[Dict[str, Any]] = None,
    ecu_resources: Optional[Dict[str, Any]] = None,
    max_workers: Optional[int] = None,
    on_module_done: Optional[Callable[[ModuleGenOutcome], None]] = None,
    is_cancelled: Optional[Callable[[], bool]] = None,
) -> List[ModuleGenOutcome]:
    """Run ``tasks`` in parallel across spawned worker processes in LPT order.

    Tasks sharing the same target module directory (e.g. multi-instance modules
    such as ``Wdg`` and ``Wdg_001``) are serialized within the same worker in
    their original order to avoid directory/file write races.

    When ``shared_eb_build_args`` is supplied, the bulky ``SymbolTable`` is not
    pickled into the temporary file; instead each spawned worker builds its own
    shared ``SymbolTable`` in parallel during ``_worker_init`` (reducing temp
    payload size by ~70% and avoiding extra main-process RAM allocation).

    Raises ``pickle.PicklingError`` / ``TypeError`` if ``all_configs`` or
    ``shared_eb_context`` contains unpicklable objects (such as unit-test mocks),
    allowing callers to fall back seamlessly to in-process execution.
    """
    if not tasks:
        return []

    grouped = _group_tasks_by_output_dir(tasks, all_configs)
    ordered_groups = sorted(
        grouped,
        key=lambda g: (-sum(t.estimated_cost for t in g), g[0].name),
    )
    group_costs = [sum(t.estimated_cost for t in g) for g in ordered_groups]

    # Write shared payload once to a temporary file before spawning workers.
    fd, payload_path = tempfile.mkstemp(prefix="bsw_codegen_", suffix=".pkl")
    try:
        payload_dict: Dict[str, Any] = {
            "all_configs": all_configs,
            "ecu_resources": ecu_resources,
        }
        if shared_eb_build_args is not None:
            payload_dict["shared_eb_build_args"] = shared_eb_build_args
        else:
            payload_dict["shared_eb_context"] = shared_eb_context

        with os.fdopen(fd, "wb") as f:
            pickle.dump(payload_dict, f, protocol=pickle.HIGHEST_PROTOCOL)
        payload_bytes = os.path.getsize(payload_path)

        workers = (
            max_workers
            if max_workers is not None
            else default_worker_count(
                len(ordered_groups),
                task_costs=group_costs,
                payload_bytes=payload_bytes,
            )
        )
        workers = max(1, min(workers, len(ordered_groups)))

        ctx = multiprocessing.get_context("spawn")
        outcomes: List[ModuleGenOutcome] = []
        pool = ProcessPoolExecutor(
            max_workers=workers,
            mp_context=ctx,
            initializer=_worker_init,
            initargs=(payload_path,),
        )
        cancelled = False
        try:
            future_to_group = {
                pool.submit(_run_module_group, grp): grp for grp in ordered_groups
            }
            for fut in as_completed(future_to_group):
                if is_cancelled is not None and is_cancelled():
                    cancelled = True
                    break
                grp = future_to_group[fut]
                try:
                    grp_outcomes = fut.result()
                except Exception as exc:
                    grp_outcomes = [
                        ModuleGenOutcome(name=spec.name, status="FAIL", detail=str(exc))
                        for spec in grp
                    ]
                for outcome in grp_outcomes:
                    _replay_worker_logs(outcome)
                    outcomes.append(outcome)
                    if on_module_done is not None:
                        on_module_done(outcome)
        finally:
            if cancelled:
                # Terminate in-flight worker processes so cancellation returns promptly
                # without leaving orphan processes reading payload_path after unlink.
                procs = getattr(pool, "_processes", None) or {}
                for proc in list(procs.values()):
                    try:
                        proc.terminate()
                    except Exception:
                        pass
            pool.shutdown(wait=True, cancel_futures=cancelled)
        return outcomes
    finally:
        try:
            os.unlink(payload_path)
        except OSError:
            pass
