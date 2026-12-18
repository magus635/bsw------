"""Model-driven platform generators for ComStack_Cfg.h, <Mod>_MemMap.h, and vBRS."""

from dataclasses import dataclass, field
import logging
from pathlib import Path
import re
import tempfile
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

logger = logging.getLogger(__name__)


@dataclass
class PlatformGenReport:
    """Summary of generated, unchanged, or skipped platform files."""

    generated_files: List[Path] = field(default_factory=list)
    unchanged_files: List[Path] = field(default_factory=list)
    skipped: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)


def _ar_leaf(path: Optional[str]) -> str:
    if not path:
        return ""
    return str(path).strip().rstrip("/").rsplit("/", 1)[-1]


def _iter_by_def(cfg: Any, def_leaf: str) -> List[Any]:
    if cfg is None:
        return []
    out: List[Any] = []

    def _walk(c: Any) -> None:
        if _ar_leaf(getattr(c, "definition_ref", None)) == def_leaf:
            out.append(c)
        for sub in getattr(c, "sub_containers", []) or []:
            _walk(sub)

    for top in getattr(cfg, "containers", []) or []:
        _walk(top)
    return out


def _first_by_def(cfg: Any, def_leaf: str) -> Optional[Any]:
    hits = _iter_by_def(cfg, def_leaf)
    return hits[0] if hits else None


def _param_val(c: Any, name: str, default: Any = None) -> Any:
    if c is None:
        return default
    pv = getattr(c, "parameter_values", {}).get(name)
    return default if pv is None or pv.value is None else pv.value


def _param_bool(c: Any, name: str, default: bool = False) -> bool:
    raw = _param_val(c, name, None)
    if raw is None:
        return default
    if isinstance(raw, bool):
        return raw
    if isinstance(raw, (int, float)):
        return bool(raw)
    text = str(raw).strip().lower()
    if text in ("true", "1", "yes", "on"):
        return True
    if text in ("false", "0", "no", "off"):
        return False
    return default


def _param_int(c: Any, name: str, default: Optional[int] = None) -> Optional[int]:
    raw = _param_val(c, name, None)
    if raw is None or isinstance(raw, bool):
        return default
    try:
        return int(str(raw).strip(), 0)
    except ValueError:
        try:
            return int(float(str(raw).strip()))
        except ValueError:
            return default


def _ref_leaf(c: Any, name: str) -> str:
    if c is None:
        return ""
    rv = getattr(c, "reference_values", {}).get(name)
    if rv is not None and getattr(rv, "value_ref", None):
        return _ar_leaf(rv.value_ref)
    for r in getattr(c, "multi_reference_values", {}).get(name, []) or []:
        if getattr(r, "value_ref", None):
            return _ar_leaf(r.value_ref)
    return ""


def _sanitize_c_ident(raw: str, default: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_]+", "_", str(raw or "").strip()).strip("_")
    if not cleaned:
        return default
    if cleaned[0].isdigit():
        return f"_{cleaned}"
    return cleaned


def _cfg_for(project: Any, module_name: str) -> Optional[Any]:
    mgrs = getattr(project, "module_managers", {}) or {}
    mgr = mgrs.get(module_name)
    return getattr(mgr, "configuration", None) if mgr is not None else None


# ----------------------------------------------------------------------
# ComStack_Cfg.h (template-driven, rule-recovered from EcuC_AsrEcuC JET)
# ----------------------------------------------------------------------

def render_comstack_cfg_h(project: Any) -> Optional[str]:
    """Render ``ComStack_Cfg.h`` through the project's EcuC template source.

    Preserves the DaVinci behavior recovered from ``ComStackCfgHJet``:
    the file is always emitted with its prefix, guard and suffix; the two
    PduIdType/PduLengthType typedefs appear only when ``EcucPduCollection``
    exists.  No ``Std_Types.h`` include is added (matches the reference
    consumption convention).  Unsupported enum values fail via the template
    ``[!ERROR!]`` path instead of silently falling back.

    Returns the rendered header text when a bound EcuC template source produced
    it, or ``None`` when EcuC is not loaded or no permitted template source is
    bound (callers treat this as skipped, matching the generator's existing
    no-template semantics).
    """
    ecuc_cfg = _cfg_for(project, "EcuC")
    if ecuc_cfg is None:
        return None
    mgr = (getattr(project, "module_managers", {}) or {}).get("EcuC")
    module_def = getattr(mgr, "module_def", None) if mgr is not None else None
    if module_def is None:
        return None

    from ..core import project_paths
    overlay_root, pkg_tpl = project_paths.template_sources(project, "EcuC")

    from .generator import CodeGenerator
    generator = CodeGenerator(
        module_def,
        ecuc_cfg,
        project_template_dir=overlay_root,
        package_template_dir=pkg_tpl,
        all_configurations={
            k: (m.module_def, m.configuration)
            for k, m in (getattr(project, "module_managers", {}) or {}).items()
            if m.configuration is not None
        },
        ecu_resources=getattr(project, "ecu_resources", None),
        selected_chip=getattr(project, "selected_chip", None),
        project_root=project_paths.project_root(project),
        package_dir_name=project_paths.package_dir_name(project, "EcuC"),
        project_variants=getattr(project, "project_variants", None),
    )

    with tempfile.TemporaryDirectory() as td:
        out_root = Path(td)
        ok = generator.generate_all(out_root, flat=True)
        if not ok:
            if getattr(generator, "last_status", None) == "skipped":
                return None
            # Preserve the platform API's ValueError contract for invalid
            # ComStack configuration, even though validation now runs in a template.
            raise ValueError(
                f"ComStack template rendering failed: {generator.last_error or 'unknown error'}"
            )
        # The bound EcuC template source may provide the module's own templates
        # (e.g. EcuC_Cfg.h) without declaring ComStack_Cfg.h.  Without a ComStack
        # template there is no rule-recovered source, so report skipped (None)
        # exactly like any other module without a template; never synthesize it.
        cs_file = out_root / "include" / "ComStack_Cfg.h"
        if not cs_file.is_file():
            return None
        return cs_file.read_text(encoding="utf-8")


# ----------------------------------------------------------------------
# Batch <Mod>_MemMap.h (with LlvmHighTec #pragma clang section support)
# ----------------------------------------------------------------------

_VIRTUAL_MEMMAP_MODULES = frozenset({"MemMap", "EcuC", "vBaseEnv", "vLinkGen"})

_MEMMAP_SECTIONS: Tuple[Tuple[str, str, str], ...] = (
    ("CODE", "text", ".MSR_CODE"),
    ("APPL_CODE", "text", ".MSR_CODE"),
    ("STARTUP_CODE", "text", ".MSR_CODE"),
    ("RAM_CODE", "text", ".MSR_CODE"),
    ("CONST_8", "rodata", ".MSR_CONST"),
    ("CONST_16", "rodata", ".MSR_CONST"),
    ("CONST_32", "rodata", ".MSR_CONST"),
    ("CONST_64", "rodata", ".MSR_CONST"),
    ("CONST_8BIT", "rodata", ".MSR_CONST"),
    ("CONST_16BIT", "rodata", ".MSR_CONST"),
    ("CONST_32BIT", "rodata", ".MSR_CONST"),
    ("CONST_BOOLEAN", "rodata", ".MSR_CONST"),
    ("CONST_UNSPECIFIED", "rodata", ".MSR_CONST"),
    ("CONST_PBCFG", "rodata", ".MSR_PBCFG_CONST"),
    ("PBCFG", "rodata", ".MSR_PBCFG_CONST"),
    ("PBCFG_ROOT", "rodata", ".MSR_PBCFG_CONST"),
    ("VAR_NOINIT_8", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NOINIT_16", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NOINIT_32", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NOINIT_64", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NOINIT_8BIT", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NOINIT_16BIT", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NOINIT_32BIT", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NOINIT_BOOLEAN", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NOINIT_UNSPECIFIED", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NO_INIT_8", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NO_INIT_16", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NO_INIT_32", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NO_INIT_64", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NO_INIT_BOOLEAN", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NO_INIT_UNSPECIFIED", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NOCACHE_NO_INIT_8", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NOCACHE_NO_INIT_16", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NOCACHE_NO_INIT_32", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_NOCACHE_NO_INIT_UNSPECIFIED", "bss", ".MSR_VAR_NOINIT"),
    ("VAR_CLEARED_8", "bss", ".MSR_VAR_CLEARED"),
    ("VAR_CLEARED_16", "bss", ".MSR_VAR_CLEARED"),
    ("VAR_CLEARED_32", "bss", ".MSR_VAR_CLEARED"),
    ("VAR_CLEARED_64", "bss", ".MSR_VAR_CLEARED"),
    ("VAR_CLEARED_BOOLEAN", "bss", ".MSR_VAR_CLEARED"),
    ("VAR_CLEARED_UNSPECIFIED", "bss", ".MSR_VAR_CLEARED"),
    ("VAR_INIT_8", "data", ".MSR_VAR_INIT"),
    ("VAR_INIT_16", "data", ".MSR_VAR_INIT"),
    ("VAR_INIT_32", "data", ".MSR_VAR_INIT"),
    ("VAR_INIT_64", "data", ".MSR_VAR_INIT"),
    ("VAR_INIT_BOOLEAN", "data", ".MSR_VAR_INIT"),
    ("VAR_INIT_UNSPECIFIED", "data", ".MSR_VAR_INIT"),
    ("VAR_ZERO_INIT_8", "bss", ".MSR_VAR_ZERO_INIT"),
    ("VAR_ZERO_INIT_16", "bss", ".MSR_VAR_ZERO_INIT"),
    ("VAR_ZERO_INIT_32", "bss", ".MSR_VAR_ZERO_INIT"),
    ("VAR_ZERO_INIT_BOOLEAN", "bss", ".MSR_VAR_ZERO_INIT"),
    ("VAR_ZERO_INIT_UNSPECIFIED", "bss", ".MSR_VAR_ZERO_INIT"),
    ("VAR_SAVED_ZONE0_UNSPECIFIED", "bss", ".MSR_VAR_SAVED_ZONE"),
    ("APPL_DATA", "data", ".MSR_VAR_INIT"),
)


def render_module_memmap_h(
    module_name: str,
    *,
    compiler: str = "ads",
    extra_sections: Sequence[Tuple[str, str, str]] = (),
) -> str:
    """Render ``<Mod>_MemMap.h`` compatible with MICROSAR section-open guards and LlvmHighTec.

    Targets using Clang section pragmas (``ads``, ``armclang``, ``llvmhightec``, ``clang``,
    ``llvm``) emit real section-placement pragmas. ``host``/``none`` emit pragma-free guard-only
    headers explicitly intended for host C99 syntax checks; real target compilers without pragma
    support (such as ``gcc``) are rejected unless an EB MemMap template is provided.
    """
    mod_ident = "".join(ch if ch.isalnum() else "_" for ch in module_name)
    mod_upper = mod_ident.upper()
    compiler_norm = (compiler or "").strip().lower()
    use_clang_pragma = compiler_norm in {"ads", "armclang", "llvmhightec", "clang", "llvm"}
    host_noop = compiler_norm in {"host", "none"}
    if not use_clang_pragma and not host_noop:
        raise ValueError(f"Missing MemMap template for compiler {compiler!r} and module {mod_ident}")

    sections: List[Tuple[str, str, str]] = list(_MEMMAP_SECTIONS)
    seen_secs = {sec for sec, _k, _e in sections}
    for sec, kind, elf_sec in extra_sections:
        if sec not in seen_secs:
            seen_secs.add(sec)
            sections.append((sec, kind, elf_sec))

    entries: List[Tuple[str, str, str, str]] = [
        (mod_upper, sec, kind, elf_sec) for sec, kind, elf_sec in sections
    ]
    if mod_ident != mod_upper:
        for sec, kind, elf_sec in (
            ("CODE", "text", ".MSR_CODE"),
            ("CONST_UNSPECIFIED", "rodata", ".MSR_CONST"),
            ("VAR_NOINIT_UNSPECIFIED", "bss", ".MSR_VAR_NOINIT"),
            ("VAR_INIT_UNSPECIFIED", "data", ".MSR_VAR_INIT"),
            ("VAR_ZERO_INIT_UNSPECIFIED", "bss", ".MSR_VAR_ZERO_INIT"),
        ):
            entries.append((mod_ident, sec, kind, elf_sec))

    header_comment = (
        "/* AUTOSAR BSW Configurator generated host stub Memory Mapping header (pragma-free for C99 host checks, no include guard by design) */"
        if host_noop
        else "/* AUTOSAR BSW Configurator generated Memory Mapping header (no include guard by design) */"
    )
    lines: List[str] = [
        header_comment,
        "#ifndef MICROSAR_DISABLE_MEMMAP",
        "# define MEMMAP_ERROR",
    ]
    for idx, (prefix, sec, kind, elf_sec) in enumerate(entries):
        branch = "#if" if idx == 0 else "#elif"
        start_sym = f"{prefix}_START_SEC_{sec}"
        stop_sym = f"{prefix}_STOP_SEC_{sec}"
        open_sym = f"{prefix}_{sec}_OPEN"

        lines.extend([
            f"{branch} defined {start_sym}",
            "# ifdef MEMMAP_SECTION_OPEN",
            f"#  error Using {start_sym} is not possible as a memory section has already been opened.",
            "# endif",
            "# define MEMMAP_SECTION_OPEN",
            f"# define {open_sym}",
        ])
        if use_clang_pragma and kind in ("rodata", "data", "bss"):
            lines.append(f'# pragma clang section {kind} = "{elf_sec}"')
        elif use_clang_pragma and kind == "text":
            lines.append(f'# pragma clang section text = "{elf_sec}"')
        lines.extend([
            f"# undef {start_sym}",
            "# undef MEMMAP_ERROR",
            f"#elif defined {stop_sym}",
            "# ifndef MEMMAP_SECTION_OPEN",
            f"#  error Using {stop_sym} is not possible as no memory section has been opened.",
            "# endif",
            "# undef MEMMAP_SECTION_OPEN",
            f"# ifndef {open_sym}",
            f"#  error Using {stop_sym} is not possible as the corresponding memory section has not been opened.",
            "# endif",
            f"# undef {open_sym}",
        ])
        if use_clang_pragma and kind in ("text", "rodata", "data", "bss"):
            lines.append(f'# pragma clang section {kind} = ""')
        lines.extend([
            f"# undef {stop_sym}",
            "# undef MEMMAP_ERROR",
        ])

    lines.extend([
        "#endif /* section match */",
        "#ifdef MEMMAP_ERROR",
        f'# error "Error in {module_name}_MemMap.h: MemMap section not mapped"',
        "#endif",
        "#endif /* MICROSAR_DISABLE_MEMMAP */",
        "",
    ])
    return "\n".join(lines)


# ----------------------------------------------------------------------
# vBRS Headers & Makefile.config.generated (from vBRS + vBaseEnv + Os)
# ----------------------------------------------------------------------


def _integer(raw: Any, field: str, minimum: int = 0) -> int:
    if not re.fullmatch(r"[0-9]+", str(raw).strip()) or int(raw) < minimum:
        raise ValueError(f"vBRS: {field} must be an integer >= {minimum}, got {raw!r}")
    return int(raw)


def _clock(raw: Any, field: str) -> int:
    """Vector encodes whole MHz as MHz and preserves other frequencies in Hz."""
    hz = _integer(raw, field, 1)
    return hz // 1_000_000 if hz % 1_000_000 == 0 else hz


def _vbrs_derivative(project):
    vbase_cfg = _cfg_for(project, "vBaseEnv")
    selected = _ref_leaf(_first_by_def(vbase_cfg, "vBaseEnvGeneral"), "vBaseEnvTestedDerivativeRef")
    candidates = _iter_by_def(vbase_cfg, "vBaseEnvDerivativeInformation")
    if selected:
        candidates = [c for c in candidates if selected in (c.short_name, _param_val(c, "vBaseEnvTestedDerivative"))]
    if len(candidates) > 1 or (selected and not candidates):
        raise ValueError(f"vBRS: ambiguous or unresolved vBaseEnvTestedDerivativeRef {selected!r}")
    return candidates[0] if candidates else None


def _referenced_core_id(item, field, candidates, key):
    """Resolve the actual ECUC reference, including its parent when leaf names repeat."""
    ref = item.reference_values.get(field)
    target = ref.value_ref.rstrip("/") if ref and ref.value_ref else ""
    if not target:
        return None
    hits = [node for node in candidates if node.short_name == _ar_leaf(target)]
    if len(hits) > 1:
        hits = [node for node in hits if target.endswith("/" + node.get_path().split("/", 2)[-1])]
    if len(hits) != 1:
        raise ValueError(f"vBRS core mapping: ambiguous or missing {field} {target}")
    return _integer(_param_val(hits[0], key), key)


def validate_vbrs_header(project):
    """Two-file EB headers need HW inputs, but do not consume linker stack regions."""
    from .startup_inputs import project_startup_inputs, startup_variant

    project = startup_variant(project)
    chip, _ = project_startup_inputs(project)
    hw = _first_by_def(_cfg_for(project, "vBRS"), "vBRSHwConfig")
    for key in ("vBRSOscClock", "vBRSTimebaseClock", "vBRSPeriphClock"):
        _clock(_param_val(hw, key), key)
    if not re.fullmatch(r"[A-Za-z0-9_]+", str(_param_val(hw, "vBRSCompilerInstructionSet", ""))):
        raise ValueError("vBRS: missing or invalid vBRSCompilerInstructionSet")
    if _param_bool(hw, "vBRSCompilerEnableFPU", None) is None:
        raise ValueError("vBRS: missing or invalid vBRSCompilerEnableFPU")
    deriv = _vbrs_derivative(project)
    if chip and deriv:
        for key, param in (("cpu_frequency", "vBaseEnvCpuMaxFrequency"),
                           ("vector_derivative_id", "vBaseEnvTestedDerivative"),
                           ("core_type", "vBaseEnvCpuCore")):
            actual, declared = chip.metadata.get(key), _param_val(deriv, param)
            if actual is not None and declared is not None and str(actual) != str(declared):
                raise ValueError(f"vBRS: {chip.name} {key}={actual} conflicts with {param}={declared}")


def _os_core_records(project):
    """Resolve logical/physical IDs before the scan has created any stack regions."""
    os_cfg = _cfg_for(project, "Os")
    mappings = _iter_by_def(os_cfg, "OsCoreIdMappingConfig")
    direct = _iter_by_def(os_cfg, "OsCore")
    refs = {_ref_leaf(app, "OsApplicationCoreRef") for app in _iter_by_def(os_cfg, "OsApplication")}
    refs.discard("")
    ids = []
    known_refs = set()
    ecuc = _iter_by_def(_cfg_for(project, "EcuC"), "EcucCoreDefinition")
    physical_cores = _iter_by_def(os_cfg, "OsPhysicalCore")
    if mappings or direct:
        for item in mappings or direct:
            logical = _referenced_core_id(item, "OsCoreId" if mappings else "OsCoreEcucCoreRef",
                                          ecuc, "EcucCoreId")
            physical = _referenced_core_id(item, "OsCorePhysicalCoreRef", physical_cores, "OsPhysicalCoreId")
            for field, resolved in (("OsCoreId", logical), ("OsPhysicalCoreId", physical)):
                value = _param_val(item, field)
                if resolved is not None and value is not None and resolved != _integer(value, field):
                    raise ValueError(f"vBRS core mapping: conflicting {field} for {item.short_name}")
            if logical is None:
                logical = _integer(_param_val(item, "OsCoreId"), "OsCoreId")
            if physical is None:
                physical = _integer(_param_val(item, "OsPhysicalCoreId", None if mappings else logical),
                                    "OsPhysicalCoreId")
            aliases = {item.short_name, _ref_leaf(item, "OsCoreId" if mappings else "OsCoreEcucCoreRef")}
            known_refs.update(aliases)
            asr = bool(refs & aliases) or bool(_ref_leaf(item, "OsKernelApplication")) or (not mappings and not refs)
            ids.append((logical, physical, _param_bool(item, "OsCoreIsAutosar", asr)))
    unknown = refs - known_refs
    if unknown:
        raise ValueError(f"vBRS core mapping: unknown OsApplicationCoreRef {sorted(unknown)}")
    if len({i[0] for i in ids}) != len(ids) or len({i[1] for i in ids}) != len(ids):
        raise ValueError("vBRS core mapping: duplicate logical or physical ID")
    return ids


def startup_core_mapping(project, layout):
    """Mapping used when scanning BrsHw labels before stack placement."""
    from ..core.memmap.config import startup_core
    from .startup_inputs import startup_variant

    project = startup_variant(project)
    ids = _os_core_records(project)
    if ids:
        return {physical: logical for logical, physical, _ in ids}
    general = _first_by_def(_cfg_for(project, "vBRS"), "vBRSGeneral")
    if _param_bool(general, "vBRSEnableMultiCoreSupport", None) is False:
        return {startup_core(layout): 0}
    return None


def _vbrs_cores(project, layout, multicore):
    from ..core.memmap.config import DEFAULT_STACK_SIZE, STACK, startup_core, startup_stack_min_size, startup_stack_regions
    from ..core.memmap.factory import layout_sizes, load_factory

    boot = startup_core(layout)
    ids = _os_core_records(project)
    has_os_mapping = bool(ids)
    if not ids:
        if multicore is not False:
            raise ValueError("vBRS requires an Os core mapping or explicit single-core mode")
        ids.append((0, boot, False))
    if boot not in {i[1] for i in ids}:
        raise ValueError(f"vBRS core mapping: missing startup_core {boot}")
    result = []
    stacks = startup_stack_regions(layout, (physical for _, physical, _ in ids))
    minimum = max(1, startup_stack_min_size(layout))
    sizes = None
    for logical, physical, asr in sorted(ids):
        name = stacks[physical]
        region = layout.region(name)
        if not region or region.kind != STACK:
            raise ValueError(f"vBRS: missing startup stack {name}")
        size = region.size
        if size is None:
            if sizes is None:
                chip = layout.chip or getattr(project, "selected_chip", None) or getattr(
                    getattr(project, "chip_definition", None), "name", "")
                factory = load_factory(chip)
                sizes = layout_sizes(factory.layout if factory else None)
            size = sizes.get(name, DEFAULT_STACK_SIZE)
        size = _integer(size, name, minimum)
        result.append((logical, physical, asr, size))
    return result, has_os_mapping


def resolve_vbrs_inputs(project: Any) -> Optional[Dict[str, Any]]:
    """Resolve both vBRS generation paths without assuming a target platform."""
    from ..core.memmap.regions import available_core_ids
    from .startup_inputs import project_startup_inputs, startup_variant

    project = startup_variant(project)
    vbrs_cfg = _cfg_for(project, "vBRS")
    if vbrs_cfg is None:
        return None
    chip, layout = project_startup_inputs(project)
    vbrs_gen = _first_by_def(vbrs_cfg, "vBRSGeneral")
    hw_cfg = _first_by_def(vbrs_cfg, "vBRSHwConfig")
    mem_init = _first_by_def(vbrs_cfg, "vBRSMemoryInit")
    deriv = _vbrs_derivative(project)
    metadata = chip.metadata if chip is not None else {}
    core_meta = metadata.get("cores", {})
    if not isinstance(core_meta, dict):
        raise ValueError("vBRS: invalid chip metadata.cores")

    def platform_value(key, param):
        value = _param_val(deriv, param)
        if chip is None:
            if value is None:
                raise ValueError(f"vBRS: missing chip {key} or {param}")
            return value
        chip_value = metadata.get(key) if key != "cores.count" else core_meta.get("count")
        if chip_value is None:
            raise ValueError(f"vBRS: missing chip metadata.{key}")
        if value is not None and str(value) != str(chip_value):
            raise ValueError(f"vBRS: {param}={value} conflicts with chip {key}={chip_value}")
        return chip_value

    derivative = platform_value("vector_derivative_id", "vBaseEnvTestedDerivative")
    cpu_core = platform_value("core_type", "vBaseEnvCpuCore")
    cpu_max_mhz = _clock(platform_value("cpu_frequency", "vBaseEnvCpuMaxFrequency"), "cpu_frequency")
    core_amount = _integer(platform_value("cores.count", "vBaseEnvCpuCoreAmount"), "cores.count", 1)
    if layout is None:
        raise ValueError("vBRS: missing memorymap.json startup stacks")
    osc_mhz = _clock(_param_val(hw_cfg, "vBRSOscClock"), "vBRSOscClock")
    tb_mhz = _clock(_param_val(hw_cfg, "vBRSTimebaseClock"), "vBRSTimebaseClock")
    periph_mhz = _clock(_param_val(hw_cfg, "vBRSPeriphClock"), "vBRSPeriphClock")
    instr_set = _param_val(hw_cfg, "vBRSCompilerInstructionSet")
    for key, value in (("vector_derivative_id", derivative), ("core_type", cpu_core),
                       ("vBRSCompilerInstructionSet", instr_set)):
        if not isinstance(value, str) or not re.fullmatch("[A-Za-z0-9_]+", value):
            raise ValueError(f"vBRS: missing or invalid {key}")
    instr_set = instr_set.upper()
    fpu_used = _param_bool(hw_cfg, "vBRSCompilerEnableFPU", None)
    if fpu_used is None:
        raise ValueError("vBRS: missing or invalid vBRSCompilerEnableFPU")
    if not fpu_used and any(_param_bool(t, "OsTaskUsesFpu") for t in _iter_by_def(_cfg_for(project, "Os"), "OsTask")):
        raise ValueError("vBRSCompilerEnableFPU=false conflicts with OsTaskUsesFpu")
    multicore = _param_bool(vbrs_gen, "vBRSEnableMultiCoreSupport", core_amount > 1)
    cores, has_os_mapping = _vbrs_cores(project, layout, multicore)
    core_ids = [row[1] for row in cores]
    if len(cores) > core_amount:
        raise ValueError("vBRS: Os core mapping exceeds cores.count")
    available = available_core_ids(core_meta)
    if available is not None and not set(core_ids).issubset(available):
        raise ValueError("vBRS: Os core mapping conflicts with chip cores.available")
    # Preserve the eight compatibility flags required by the original BRS makefiles,
    # and include sparse higher physical IDs without allocating up to max(ID).
    used_cores = {idx: int(idx in core_ids) for idx in sorted(set(range(8)) | set(core_ids))}
    first_inst = _param_bool(vbrs_gen, "vBRSFirstInstance", True)
    exec_inst = str(_param_val(vbrs_gen, "vBRSExecutionInstance", "Application")).strip()
    fbl_exc_ram = _param_bool(vbrs_gen, "vBRSFblSupportExceptionTableInRam", False)
    hyp_guest = _param_bool(vbrs_gen, "vBRSHypervisorGuest", False)

    return {
        "hw_version": _integer(metadata.get("brs_hw_config_version", 404), "brs_hw_config_version", 1),
        "has_os_mapping": has_os_mapping,
        "osc_mhz": osc_mhz,
        "tb_mhz": tb_mhz,
        "periph_mhz": periph_mhz,
        "derivative": derivative,
        "cpu_core": cpu_core,
        "cpu_max_mhz": cpu_max_mhz,
        "core_amount": core_amount,
        "cores": cores,
        "core_ids": core_ids,
        "used_cores": used_cores,
        "instr_set": instr_set,
        "fpu_used": fpu_used,
        "multicore": multicore,
        "first_inst": first_inst,
        "exec_inst": exec_inst,
        "fbl_exc_ram": fbl_exc_ram,
        "hyp_guest": hyp_guest,
        "pat_blocks": _param_int(mem_init, "vBRSInitPatternBlocks", 0) or 0,
        "pat_hr_blocks": _param_int(mem_init, "vBRSInitPatternHardResetBlocks", 0) or 0,
        "pat_areas": _param_int(mem_init, "vBRSInitPatternAreas", 0) or 0,
        "pat_hr_areas": _param_int(mem_init, "vBRSInitPatternHardResetAreas", 0) or 0,
        "init_64bit": _param_bool(mem_init, "vBRSInitEnable64BitInitPattern", False),
        "disable_mem_init": _param_bool(mem_init, "vBRSDisableMemoryInitGlobally", False),
        "support_leds": _param_bool(vbrs_gen, "vBRSEnableSupportLEDs", False),
        "fbl_support": exec_inst in ("FBL", "FBL_Updater", "BM", "BM_FBL"),
        "hsm_support": exec_inst in ("HSM", "HSM_Updater"),
        "hypervisor_support": exec_inst == "Hypervisor",
    }


def render_vbrs_files(project: Any) -> Dict[str, str]:
    """Render ``vBrsCfg.h``, ``vBrs_Lcfg.h``, ``vBrs_Lcfg.c``, and ``Makefile.config.generated``."""
    ctx = resolve_vbrs_inputs(project)
    if ctx is None:
        return {}

    n_cores = len(ctx["cores"])
    # 1. vBrsCfg.h
    cfg_h: List[str] = [
        "#ifndef _VBRSCFG_H_",
        "#define _VBRSCFG_H_",
        "",
        "#if !defined (BRS_INCLUDED_BY_ASM_FILE)",
        '# include "Std_Types.h"',
        "#endif",
        "",
        "#define BASIC_RUNTIME_SYSTEM_TYPE_MSR4",
        f"#define BRS_GENERATED_HW_CONFIG_VERSION {ctx['hw_version']}U",
        "",
    ]
    if ctx["first_inst"]:
        cfg_h.append("#define BRS_FIRST_EXECUTION_INSTANCE")
    if ctx["hypervisor_support"]:
        cfg_h.append("#define BRS_ENABLE_HYPERVISOR_SUPPORT")
    if ctx["hyp_guest"]:
        cfg_h.append("#define BRS_HYPERVISOR_GUEST_EXECUTION_INSTANCE")
    if ctx["multicore"]:
        cfg_h.append("#define BRS_ENABLE_OS_MULTICORESUPPORT")
    if ctx["fbl_support"]:
        cfg_h.append("#define BRS_ENABLE_FBL_SUPPORT")
    if ctx["hsm_support"]:
        cfg_h.append("#define BRS_ENABLE_HSM_SUPPORT")
    if ctx["fbl_exc_ram"]:
        cfg_h.append("#define BRS_FBL_EXCEPTIONTABLE_IN_RAM")
    if ctx["support_leds"]:
        cfg_h.append("#define BRS_ENABLE_SUPPORT_LEDS")
    cfg_h.extend([
        f"#define BRS_OSC_CLK {ctx['osc_mhz']}",
        f"#define BRS_TIMEBASE_CLOCK {ctx['tb_mhz']}",
        f"#define BRS_PERIPH_CLOCK {ctx['periph_mhz']}",
        f"#define BRS_DERIVATIVE_{ctx['derivative']}",
        f"#define BRS_CPU_CORE_{ctx['cpu_core']}",
        f"#define BRS_CPU_MAX_FREQUENCY {ctx['cpu_max_mhz']}",
        f"#define BRS_CPU_CORE_AMOUNT {ctx['core_amount']}",
        f"#define BRS_INSTRUCTION_SET_{ctx['instr_set']}",
    ])
    if ctx["fpu_used"]:
        cfg_h.append("#define BRS_FPU_USED")
    if ctx["init_64bit"]:
        cfg_h.append("#define BRS_ENABLE_64BIT_INIT_PATTERN")
    if ctx["disable_mem_init"]:
        cfg_h.append("#define BRS_DISABLE_MEMORY_INIT_GLOBALLY")
    cfg_h.extend([
        f"#define BRS_INIT_PATTERN_BLOCKS (0x{ctx['pat_blocks']:X}UL)",
        f"#define BRS_INIT_PATTERN_HARDRESET_BLOCKS (0x{ctx['pat_hr_blocks']:X}UL)",
        f"#define BRS_INIT_PATTERN_AREAS (0x{ctx['pat_areas']:X}UL)",
        f"#define BRS_INIT_PATTERN_HARDRESET_AREAS (0x{ctx['pat_hr_areas']:X}UL)",
        "",
        "#endif /*_VBRSCFG_H_*/",
        "",
    ])

    # 2. vBrs_Lcfg.h
    lcfg_h = "\n".join([
        "#ifndef _VBRSLCFG_H_",
        "#define _VBRSLCFG_H_",
        "",
        '#include "Std_Types.h"',
        '#include "BrsMain_Types.h"',
        '#include "BrsHw.h"',
        "",
        "#if (BRSHW_SOURCECODE_TEMPLATE_VERSION >= 0x0103u)",
        f"extern const brsMain_CoreType BrsMain_CoreConfig[{n_cores}u];",
        "extern const uint32 BrsMain_CoreConfig_Size;",
        "#endif /*BRSHW_SOURCECODE_TEMPLATE_VERSION>=0x0103u*/",
        "",
        "#endif /* _VBRSLCFG_H_ */",
        "",
    ])

    # 3. vBrs_Lcfg.c — strictly matches 7-field brsMain_CoreType in BrsMain_Types.h
    lcfg_c: List[str] = [
        "#define VBRS_LCFG_SOURCE",
        "",
        '#include "vBrs_Lcfg.h"',
        "",
        "#if (BRSHW_SOURCECODE_TEMPLATE_VERSION >= 0x0103u)",
    ]
    ram_vector = not ctx["has_os_mapping"] and ctx["fbl_exc_ram"] and ctx["exec_inst"] not in ("Application", "HSM")
    if ram_vector:
        lcfg_c.append("extern uint32 _Brs_ExcVectRam_START;")
    for logical_id, phys_id, asr, _ in ctx["cores"]:
        lcfg_c.append(f"extern Brs_AddressOfConstType BRSHW_DEFINE_STARTUP_STACK({phys_id});")
        if asr:
            lcfg_c.extend([
                f"extern Brs_AddressOfConstType BRSHW_DEFINE_EXCVEC({logical_id});",
                f"extern Brs_AddressOfConstType BRSHW_DEFINE_INTVEC({logical_id});",
            ])
    lcfg_c.extend([
        f"const uint32 BrsMain_CoreConfig_Size = {n_cores}u;",
        "",
        f"const brsMain_CoreType BrsMain_CoreConfig[{n_cores}u] =",
        "{",
    ])
    for i, (logical_id, phys_id, asr, size) in enumerate(ctx["cores"]):
        comma = "," if i + 1 < n_cores else ""
        exc = f"(Brs_AddressOfConstType)(&BRSHW_DEFINE_EXCVEC({logical_id}))" if asr else "BRS_DEFINE_ADDRESS_UNUSED"
        if ram_vector:
            exc = "(Brs_AddressOfConstType)&_Brs_ExcVectRam_START"
        irq = f"(Brs_AddressOfConstType)(&BRSHW_DEFINE_INTVEC({logical_id}))" if asr else "BRS_DEFINE_ADDRESS_UNUSED"
        lcfg_c.extend([
            "  {",
            f"    /* .LogicalCoreId        = */ {logical_id}u,",
            f"    /* .PhysicalCoreId       = */ {phys_id}u,",
            f"    /* .StartupStackEndLabel = */ (Brs_AddressOfConstType)(&BRSHW_DEFINE_STARTUP_STACK({phys_id})),",
            f"    /* .StartupStackSize     = */ {size}u,",
            f"    /* .CoreIsAsr            = */ {'ASR' if asr else 'NON_ASR'},",
            f"    /* .ExcVecLabel          = */ {exc},",
            f"    /* .IntVecLabel          = */ {irq}",
            f"  }}{comma}",
        ])
    lcfg_c.extend([
        "};",
        "#endif /*BRSHW_SOURCECODE_TEMPLATE_VERSION>=0x0103u*/",
        "",
    ])

    # 4. Makefile.config.generated
    mk: List[str] = [
        f"BRS_GENERATED_HW_CONFIG_VERSION = {ctx['hw_version']}",
        f"MAIN_OSC_CLK = {ctx['osc_mhz']}",
        f"TIMEBASE_CLOCK = {ctx['tb_mhz']}",
        f"PERIPH_CLOCK = {ctx['periph_mhz']}",
        f"DERIVATIVE = {ctx['derivative']}",
        f"BRS_CPU_CORE_AMOUNT = {ctx['core_amount']}",
    ]
    for cid in ctx["used_cores"]:
        mk.append(f"BRS_CPU_CORE_{cid}_USED = {ctx['used_cores'][cid]}")
    mk.extend([
        f"CPU_CORE = {ctx['cpu_core']}",
        f"INSTRUCTION_SET = {ctx['instr_set']}",
        f"FPU_USED = {1 if ctx['fpu_used'] else 0}",
    ])
    if ctx["exec_inst"] != "FlashDriver":
        mk.append(r"APP_SOURCE_LST += $(GENDATA_DIR)\vBrs_Lcfg.c")
    mk.extend([
        f"BRS_ENABLE_HSM_SUPPORT = {1 if ctx['hsm_support'] else 0}",
        f"BRS_ENABLE_FBL_SUPPORT = {1 if ctx['fbl_support'] or ctx['exec_inst'] == 'HSM_Updater' else 0}",
        f"BRS_ENABLE_HYPERVISOR_SUPPORT = {1 if ctx['hypervisor_support'] else 0}",
        f"BRS_FBL_EXCEPTIONTABLE_IN_RAM = {1 if ctx['fbl_exc_ram'] else 0}",
        f"BRS_FIRST_EXECUTION_INSTANCE = {1 if ctx['first_inst'] else 0}",
        f"BRS_HYPERVISOR_GUEST_EXECUTION_INSTANCE = {1 if ctx['hyp_guest'] else 0}",
        "",
    ])

    return {
        "vBrsCfg.h": "\n".join(cfg_h),
        "vBrs_Lcfg.h": lcfg_h,
        "vBrs_Lcfg.c": "\n".join(lcfg_c),
        "Makefile.config.generated": "\n".join(mk),
    }


def _write_if_changed(dst: Path, content: str, report: PlatformGenReport, *, force: bool = False) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not force and dst.is_file():
        try:
            if dst.read_text(encoding="utf-8") == content:
                report.unchanged_files.append(dst)
                return
        except OSError as exc:
            logger.warning("Failed to read existing platform artifact %s; rewriting (%s)", dst, exc)
    dst.write_text(content, encoding="utf-8")
    report.generated_files.append(dst)


def _ecum_partition_sections(project: Any) -> List[Tuple[str, str, str]]:
    os_cfg = _cfg_for(project, "Os")
    app_names = sorted({
        _sanitize_c_ident(c.short_name, "")
        for c in _iter_by_def(os_cfg, "OsApplication")
        if getattr(c, "short_name", "")
    })
    if not app_names:
        app_names = ["SystemApplication_OsCore0"]
    return [
        (f"VAR_PARTITION_{app.upper()}_NOCACHE_NO_INIT_32", "bss", ".MSR_VAR_NOINIT")
        for app in app_names
    ]


def _rte_partition_sections(project: Any) -> List[Tuple[str, str, str]]:
    """Collect per-OsApplication, per-OsTask, and PIM/NOCACHE RTE sections for ``Rte_MemMap.h``."""
    os_cfg = _cfg_for(project, "Os")
    app_names = sorted({
        _sanitize_c_ident(c.short_name, "")
        for c in _iter_by_def(os_cfg, "OsApplication")
        if getattr(c, "short_name", "")
    })
    if not app_names:
        app_names = ["SystemApplication_OsCore0"]
    task_names = sorted({
        _sanitize_c_ident(c.short_name, "")
        for c in _iter_by_def(os_cfg, "OsTask")
        if getattr(c, "short_name", "")
    })

    sections: List[Tuple[str, str, str]] = [
        ("VAR_DEFAULT_RTE_PIM_GROUP_UNSPECIFIED", "data", ".MSR_VAR_INIT"),
        ("VAR_ZERO_INIT_8BIT", "bss", ".MSR_VAR_ZERO_INIT"),
        ("VAR_NOCACHE_ZERO_INIT_8BIT", "bss", ".MSR_VAR_ZERO_INIT"),
        ("VAR_NOCACHE_INIT_UNSPECIFIED", "data", ".MSR_VAR_INIT"),
        ("VAR_NOCACHE_NOINIT_UNSPECIFIED", "bss", ".MSR_VAR_NOINIT"),
        ("VAR_NOCACHE_ZERO_INIT_UNSPECIFIED", "bss", ".MSR_VAR_ZERO_INIT"),
        ("VAR_GLOBALSHARED_NOCACHE_ZERO_INIT_8BIT", "bss", ".MSR_VAR_ZERO_INIT"),
    ]
    for app in app_names:
        sections.extend([
            (f"{app.upper()}_CODE", "text", ".MSR_CODE"),
            (f"VAR_{app}_INIT_UNSPECIFIED", "data", ".MSR_VAR_INIT"),
            (f"VAR_{app}_ZERO_INIT_UNSPECIFIED", "bss", ".MSR_VAR_ZERO_INIT"),
            (f"VAR_{app}_NOINIT_UNSPECIFIED", "bss", ".MSR_VAR_NOINIT"),
            (f"VAR_{app}_NOCACHE_ZERO_INIT_8BIT", "bss", ".MSR_VAR_ZERO_INIT"),
            (f"VAR_{app}_NOCACHE_INIT_UNSPECIFIED", "data", ".MSR_VAR_INIT"),
            (f"VAR_{app}_NOCACHE_NOINIT_UNSPECIFIED", "bss", ".MSR_VAR_NOINIT"),
            (f"VAR_{app}_NOCACHE_ZERO_INIT_UNSPECIFIED", "bss", ".MSR_VAR_ZERO_INIT"),
        ])
    for task in task_names:
        sections.append((f"{task.upper()}_CODE", "text", ".MSR_CODE"))

    rte_cfg = _cfg_for(project, "Rte")
    swc_idx = _load_swc_index_optional(project)
    swc_type_names: List[str] = []
    seen_swcs: Set[str] = set()

    def _add_swc_sec(raw_name: str) -> None:
        ident = _sanitize_c_ident(raw_name, "")
        if ident and ident.upper() not in seen_swcs:
            seen_swcs.add(ident.upper())
            swc_type_names.append(ident)

    for inst in _iter_by_def(rte_cfg, "RteSwComponentInstance"):
        ref_v = getattr(inst, "reference_values", {}).get("RteSoftwareComponentInstanceRef")
        iref = str(getattr(ref_v, "value_ref", "") or "").strip().rstrip("/") if ref_v else ""
        proto_name = _ar_leaf(iref) or getattr(inst, "short_name", "") or ""
        resolved_name = ""
        if swc_idx is not None:
            swc_t = swc_idx.resolve_swc_type_for_instance(iref, proto_name)
            if swc_t is not None and swc_t.short_name:
                resolved_name = swc_t.short_name
        _add_swc_sec(resolved_name or proto_name)

    if swc_idx is not None:
        for swc_sn in sorted(getattr(swc_idx, "swc_types_by_name", {}) or {}):
            _add_swc_sec(swc_sn)

    for swc_name in sorted(swc_type_names):
        sections.append((f"{swc_name.upper()}_APPL_CODE", "text", ".MSR_CODE"))

    return sections


def _load_swc_index_optional(project: Any) -> Optional[Any]:
    if getattr(project, "path", None) is None:
        return None
    try:
        from ..core import project_paths
        from .rte.swc_parser import SwcSystemIndex

        sys_dir = project_paths.resolve(project, "system")
        if Path(sys_dir).is_dir():
            return SwcSystemIndex.load_directory(Path(sys_dir))
    except Exception:
        return None
    return None


def _is_scalar_c_type(c_type: str) -> bool:
    return c_type in {
        "boolean",
        "uint8",
        "uint16",
        "uint32",
        "uint64",
        "sint8",
        "sint16",
        "sint32",
        "sint64",
        "float32",
        "float64",
        "Std_ReturnType",
    }


def render_ioc_h(
    project: Any,
    *,
    ioc_channels: Optional[Sequence[Any]] = None,
) -> Optional[str]:
    """Render C99 ``Ioc.h`` declarations from ``Os/OsIoc`` and/or extracted RTE IOC channels."""
    specs: Dict[str, Dict[str, Any]] = {}

    for ch in ioc_channels or []:
        cname = str(getattr(ch, "channel_name", "") or "").strip()
        if not cname:
            continue
        sids = [int(ep[3]) for ep in (getattr(ch, "sender_endpoints", []) or [])]
        specs[cname] = {
            "channel_name": cname,
            "c_type": str(getattr(ch, "c_type", "uint8") or "uint8"),
            "is_queued": bool(getattr(ch, "is_queued", False)),
            "is_composite": bool(getattr(ch, "is_composite", False)),
            "is_array": bool(getattr(ch, "is_array", False)),
            "sender_ids": sids if len(sids) > 1 else [],
        }

    os_cfg = _cfg_for(project, "Os")
    os_iocs = _iter_by_def(os_cfg, "OsIocCommunication")
    swc_index = _load_swc_index_optional(project) if os_iocs else None

    for ioc in os_iocs:
        cname = str(getattr(ioc, "short_name", "") or "").strip()
        if not cname or cname in specs:
            continue
        buf_len = _param_int(ioc, "OsIocBufferLength", 0) or 0
        is_queued = buf_len > 0
        raw_sids: List[Optional[int]] = []
        sender_count = 0
        dt_ref = ""
        dt_param = ""
        is_atomic_param: Optional[bool] = None

        for sub in getattr(ioc, "sub_containers", []) or []:
            sleaf = _ar_leaf(getattr(sub, "definition_ref", None))
            if sleaf == "OsIocSenderProperties":
                sender_count += 1
                raw_sids.append(_param_int(sub, "OsIocSenderId", None))
            elif sleaf == "OsIocDataProperties":
                rv = getattr(sub, "reference_values", {}).get("OsIocDataTypeRef")
                if rv is not None and getattr(rv, "value_ref", None) and not dt_ref:
                    dt_ref = str(rv.value_ref).strip().rstrip("/")
                if not dt_param:
                    dt_val = _param_val(sub, "OsIocDataType", None)
                    if dt_val is not None:
                        dt_param = str(dt_val).strip()
                if is_atomic_param is None and "OsIocDataTypeIsAtomic" in getattr(sub, "parameter_values", {}):
                    is_atomic_param = _param_bool(sub, "OsIocDataTypeIsAtomic", True)

        c_type = dt_param or _ar_leaf(dt_ref) or "uint8"
        is_array = False
        is_composite = False
        if swc_index is not None and (dt_ref or c_type):
            dt_obj = swc_index.resolve_impl_type(dt_ref) if dt_ref else swc_index.types_by_name.get(c_type)
            if dt_ref:
                c_type = swc_index.resolve_c_type_name(dt_ref, c_type)
            cur = dt_obj
            seen_dt: set = set()
            while cur is not None and getattr(cur, "category", "") == "TYPE_REFERENCE" and getattr(cur, "impl_type_ref", ""):
                if cur.ar_path in seen_dt:
                    break
                seen_dt.add(cur.ar_path)
                nxt = swc_index.resolve_impl_type(cur.impl_type_ref)
                if nxt is None:
                    break
                cur = nxt
            cat = getattr(cur, "category", "") if cur is not None else ""
            is_array = cat == "ARRAY"
            is_composite = cat in ("ARRAY", "STRUCTURE", "UNION")
        elif is_atomic_param is False and not _is_scalar_c_type(c_type):
            is_composite = True

        sids: List[int] = []
        if sender_count > 1:
            sids = [
                sid if sid is not None else idx
                for idx, sid in enumerate(raw_sids)
            ]

        specs[cname] = {
            "channel_name": cname,
            "c_type": c_type,
            "is_queued": is_queued,
            "is_composite": is_composite,
            "is_array": is_array,
            "sender_ids": sids,
        }

    if not specs and ioc_channels is None and _cfg_for(project, "Rte") is not None:
        try:
            from .rte.extractor import RteModelExtractor

            rte_model, _ = RteModelExtractor.extract(project)
            if rte_model is not None and getattr(rte_model, "ioc_channels", None):
                return render_ioc_h(project, ioc_channels=rte_model.ioc_channels)
        except Exception:
            pass

    if not specs:
        return None

    lines: List[str] = [
        "/**********************************************************************************************************************",
        " *  FILE DESCRIPTION",
        " *  -------------------------------------------------------------------------------------------------------------------",
        " *              File: Ioc.h",
        " *            Module: Os",
        " *         Generator: AUTOSAR BSW Configurator (Platform Generator)",
        " *********************************************************************************************************************/",
        "#ifndef IOC_H",
        "# define IOC_H",
        "",
        '# include "Std_Types.h"',
        '# include "Rte.h"',
        '# include "Rte_Type.h"',
        "",
        "# ifndef IOC_E_OK",
        "#  define IOC_E_OK        (RTE_E_OK)",
        "# endif",
        "# ifndef IOC_E_NOK",
        "#  define IOC_E_NOK       ((Std_ReturnType)1U)",
        "# endif",
        "# ifndef IOC_E_NO_DATA",
        "#  define IOC_E_NO_DATA   (RTE_E_NO_DATA)",
        "# endif",
        "# ifndef IOC_E_LOST_DATA",
        "#  define IOC_E_LOST_DATA (RTE_E_LOST_DATA)",
        "# endif",
        "# ifndef IOC_E_LIMIT",
        "#  define IOC_E_LIMIT     (RTE_E_LIMIT)",
        "# endif",
        "# ifndef IOC_E_CHANNEL",
        "#  define IOC_E_CHANNEL   (IOC_E_NOK)",
        "# endif",
        "",
    ]

    for cname in sorted(specs):
        sp = specs[cname]
        ctype = sp["c_type"]
        if sp["is_array"]:
            tx_param = f"const {ctype} data"
            rx_param = f"{ctype} data"
        elif sp["is_composite"]:
            tx_param = f"const {ctype} *data"
            rx_param = f"{ctype} *data"
        else:
            tx_param = f"{ctype} data"
            rx_param = f"{ctype} *data"

        sids = sp["sender_ids"]
        if sp["is_queued"]:
            lines.append(f"Std_ReturnType IocEmptyQueue_{cname}(void);")
            lines.append(f"Std_ReturnType IocReceive_{cname}({rx_param});")
            if len(sids) > 1:
                for sid in sids:
                    lines.append(f"Std_ReturnType IocSend_{cname}_{sid}({tx_param});")
            else:
                lines.append(f"Std_ReturnType IocSend_{cname}({tx_param});")
        else:
            lines.append(f"Std_ReturnType IocRead_{cname}({rx_param});")
            if len(sids) > 1:
                for sid in sids:
                    lines.append(f"Std_ReturnType IocWrite_{cname}_{sid}({tx_param});")
            else:
                lines.append(f"Std_ReturnType IocWrite_{cname}({tx_param});")
        lines.append("")

    lines.extend([
        "#endif /* IOC_H */",
        "",
    ])
    return "\n".join(lines)


def _project_memmap_template(project: Any, module: str, compiler: str) -> Optional[str]:
    """Render an optional module-supplied MemMap body in the platform stage.

    The project template owns the section names and mappings. Expose the
    implementation's ordered memory section names and the underlying ECUC
    nodes, while keeping a single output owner for <Module>_MemMap.h.
    """
    from ..core import project_paths
    from ..core.model.configuration_model import override_layer
    from .eb.renderer import Renderer

    if not getattr(project, "path", None):
        return None
    root = project_paths.resolve(project, "templates")
    package = project_paths.package_dir_name(project, module)
    for name in dict.fromkeys((package, module)):
        if not name:
            continue
        template = root / name / f"{module}_MemMap.m"
        if template.is_file():
            break
    else:
        return None

    engine = Renderer(strict=True, template_dir=template.parent)
    variant = getattr(project, "active_variant", None)
    layer = override_layer(variant) if variant else None
    for key in dict.fromkeys((module, "MemMap", "vLinkGen")):
        manager = project.module_managers.get(key)
        config = getattr(manager, "configuration", None)
        if config is not None and getattr(manager, "module_def", None) is not None:
            overrides = getattr(config, "variant_overrides", {}).get(layer) if layer else None
            engine.load_module(manager.module_def, config, variant=variant, variant_overrides=overrides)
    pkg = (getattr(project, "packages", None) or {}).get(module)
    metadata = (pkg.read_impl_metadata() or {}) if pkg else {}
    sections = " ".join(s["short_name"] for s in metadata.get("memory_sections", []) if s.get("short_name"))
    content = engine.render(
        template.read_text(encoding="utf-8-sig"), module_name=module,
        initial_variables={"Compiler": compiler, "MemorySections": sections},
        template_file=str(template),
    )
    if not content.strip():
        raise ValueError(f"Empty MemMap template output from {template}")
    return content


def _project_memmap_headers(project: Any, compiler: str) -> Optional[Dict[str, str]]:
    """Use the same project EB batch for standalone platform generation."""
    if not getattr(project, "path", None):
        return None
    managers = getattr(project, "module_managers", {}) or {}
    if "MemMap" not in managers:
        return None
    from ..core import project_paths
    from .memmap_eb import find_pack, render_headers

    overlay, _ = project_paths.template_sources(project, "MemMap")
    pack = find_pack(overlay, project_paths.package_dir_name(project, "MemMap"))
    if pack is None:
        return None
    configs = {
        name: (manager.module_def, manager.configuration)
        for name, manager in managers.items()
        if getattr(manager, "module_def", None) is not None and getattr(manager, "configuration", None) is not None
    }
    return render_headers(pack, project_paths.project_root(project), configs, getattr(project, "active_variant", None), compiler=compiler)


def generate_platform_artifacts(
    project: Any,
    output_dir: Path,
    *,
    flat: bool = False,
    include_memmap: bool = True,
    include_comstack: bool = True,
    include_vbrs: bool = True,
    include_ioc: bool = False,
    compiler: Optional[str] = None,
    force: bool = False,
) -> PlatformGenReport:
    """Write ``ComStack_Cfg.h``, batch ``<Mod>_MemMap.h``, ``vBRS``, and optional ``Ioc.h``."""
    from .startup_inputs import memmap_compiler, project_startup_inputs

    # Validate startup inputs before creating any platform outputs.
    vbrs_map = render_vbrs_files(project) if include_vbrs else {}
    if include_memmap:
        _, layout = project_startup_inputs(project, require_chip=False)
        compiler = memmap_compiler(layout, compiler)
    report = PlatformGenReport()
    out_root = Path(output_dir)
    # A later module may lack a template for the selected compiler. Finish
    # rendering the entire batch before replacing any files from the prior build.
    pending: List[Tuple[Path, str]] = []

    def _inc(mod_folder: str) -> Path:
        return (out_root / "include") if flat else (out_root / mod_folder / "include")

    def _src(mod_folder: str) -> Path:
        return (out_root / "src") if flat else (out_root / mod_folder / "src")

    if include_comstack:
        cs = render_comstack_cfg_h(project)
        if cs is not None:
            pending.append((_inc("EcuC") / "ComStack_Cfg.h", cs))
        else:
            report.skipped.append("ComStack_Cfg.h (EcuC not loaded)")

    memmap_headers = _project_memmap_headers(project, compiler) if include_memmap else None
    if memmap_headers is not None:
        for name, content in memmap_headers.items():
            pending.append((_inc("MemMap") / name, content))
    elif include_memmap:
        mgrs = getattr(project, "module_managers", {}) or {}
        memmap_set = {m for m in mgrs.keys() if m not in _VIRTUAL_MEMMAP_MODULES}
        if mgrs:
            memmap_set.add("Rte")
        if "vBRS" in mgrs:
            memmap_set.add("Brs")
        for mod_name in sorted(memmap_set):
            if mod_name == "Rte":
                from .rte.eb_overlay import render_project_memmap

                mapped = render_project_memmap(project, compiler)
            else:
                mapped = _project_memmap_template(project, mod_name, compiler)
            if mapped is not None:
                content = mapped
            else:
                if mod_name == "EcuM":
                    extra = _ecum_partition_sections(project)
                elif mod_name == "Rte":
                    extra = _rte_partition_sections(project)
                else:
                    extra = ()
                content = render_module_memmap_h(mod_name, compiler=compiler, extra_sections=extra)
            pending.append((_inc("MemMap") / f"{mod_name}_MemMap.h", content))

    if include_vbrs:
        if not vbrs_map:
            report.skipped.append("vBRS (vBRS not loaded)")
        else:
            for fname, content in vbrs_map.items():
                if fname.endswith(".c"):
                    dst = _src("vBRS") / fname
                elif fname.endswith(".h"):
                    dst = _inc("vBRS") / fname
                else:
                    dst = out_root / fname
                pending.append((dst, content))

    if include_ioc:
        ioc_h = render_ioc_h(project)
        if ioc_h is not None:
            pending.append((_inc("Os") / "Ioc.h", ioc_h))
        else:
            report.skipped.append("Ioc.h (no OsIocCommunication or RTE IOC channels)")

    for dst, content in pending:
        _write_if_changed(dst, content, report, force=force)
    return report
