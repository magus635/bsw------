"""Cross-module dependency-aware incremental code generation cache (P2-3).

Stores per-module dependency manifests in ``<project_root>/.bsw_codegen_cache/``
(strictly outside ``gen/`` so generated output directories are never polluted).

A cached module is skipped on ``generate_all(force=False)`` ONLY when ALL of the
following match the recorded manifest:
1. Generator & cache schema versions.
2. Module configuration + EVERY external module configuration actually read
   through ``SymbolTable`` during the previous generation (tracked via
   ``SymbolTable.track_access()``).
3. Active variant, per-module variant overrides, selected chip, ``flat`` layout,
   ``appl_source_dir``, and ``ecu_resources``.
4. All template files and dynamically ``[!INCLUDE!]``d macro files read during
   the previous generation (by content SHA-256).
5. Startup layout inputs (e.g. ``memorymap.json`` / chip YAML) when applicable.
6. Every previously emitted output file still exists on disk with its recorded
   content SHA-256.

Any change to any of the above invalidates the cache and triggers a full render.
"""
from __future__ import annotations

import hashlib
import json
import logging
import os
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

logger = logging.getLogger(__name__)

CACHE_SCHEMA_VERSION = 1
CACHE_DIR_NAME = ".bsw_codegen_cache"


@dataclass(frozen=True)
class ModuleCacheEntry:
    """Serialized incremental cache record for one generated module."""

    schema_version: int
    fingerprint: str
    dependencies: Tuple[str, ...]
    template_files: Tuple[str, ...]
    extra_files: Tuple[str, ...]
    outputs: Dict[str, str]  # str(resolved_path) -> sha256 hex
    memmap_batch_generated: bool = False


def _sha256_file(path: Path) -> Optional[str]:
    try:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(65536), b""):
                h.update(chunk)
        return h.hexdigest()
    except OSError:
        return None


def _hash_container(h: "hashlib._Hash", container: Any) -> None:
    h.update(str(getattr(container, "short_name", "")).encode("utf-8"))
    h.update(b"\x01")
    h.update(str(getattr(container, "definition_ref", "")).encode("utf-8"))
    h.update(b"\x01")
    h.update(str(getattr(container, "index", 0)).encode("utf-8"))
    h.update(b"\x01")

    params = getattr(container, "parameter_values", None) or {}
    for pname in sorted(params.keys()):
        pv = params[pname]
        h.update(pname.encode("utf-8"))
        h.update(b"=")
        h.update(repr(getattr(pv, "value", None)).encode("utf-8"))
        h.update(b"\x02")

    refs = getattr(container, "reference_values", None) or {}
    for rname in sorted(refs.keys()):
        rv = refs[rname]
        h.update(rname.encode("utf-8"))
        h.update(b"->")
        h.update(str(getattr(rv, "value_ref", "")).encode("utf-8"))
        h.update(b"\x02")

    mrefs = getattr(container, "multi_reference_values", None) or {}
    for mrname in sorted(mrefs.keys()):
        h.update(mrname.encode("utf-8"))
        h.update(b"->>")
        for rv in mrefs[mrname]:
            h.update(str(getattr(rv, "value_ref", "")).encode("utf-8"))
            h.update(b",")
        h.update(b"\x02")

    subs = getattr(container, "sub_containers", None) or []
    h.update(f"S{len(subs)}:".encode("utf-8"))
    for sub in subs:
        _hash_container(h, sub)
    h.update(b"\x03")


def hash_module_configuration(module_def: Any, configuration: Any) -> str:
    """Compute a deterministic SHA-256 digest of a module's configuration."""
    h = hashlib.sha256()
    h.update(str(getattr(module_def, "short_name", "")).encode("utf-8"))
    h.update(b"|")
    h.update(str(getattr(module_def, "definition_ref", "")).encode("utf-8"))
    h.update(b"|")
    h.update(str(getattr(configuration, "short_name", "")).encode("utf-8"))
    h.update(b"|")
    h.update(str(getattr(configuration, "definition_ref", "")).encode("utf-8"))
    h.update(b"|")

    containers = getattr(configuration, "containers", None) or []
    h.update(f"C{len(containers)}:".encode("utf-8"))
    for c in containers:
        _hash_container(h, c)

    overrides = getattr(configuration, "variant_overrides", None) or {}
    if overrides:
        h.update(b"|OV:")
        for layer in sorted(overrides.keys()):
            h.update(str(layer).encode("utf-8"))
            h.update(b":")
            layer_map = overrides[layer]
            if isinstance(layer_map, dict):
                for k in sorted(layer_map.keys()):
                    h.update(str(k).encode("utf-8"))
                    h.update(b"=")
                    h.update(repr(layer_map[k]).encode("utf-8"))
                    h.update(b";")
            else:
                h.update(repr(layer_map).encode("utf-8"))
    return h.hexdigest()


def hash_ecu_resources(ecu_resources: Optional[Dict[str, Any]]) -> str:
    if not ecu_resources:
        return ""
    h = hashlib.sha256()
    for k in sorted(ecu_resources.keys()):
        h.update(str(k).encode("utf-8"))
        h.update(b"=")
        h.update(repr(ecu_resources[k]).encode("utf-8"))
        h.update(b"\n")
    return h.hexdigest()


def resolve_dependency_config_keys(
    accessed_names: Iterable[str],
    all_configurations: Dict[str, Tuple[Any, Any]],
    primary_module: str,
) -> Tuple[str, ...]:
    """Map accessed SymbolTable module names back to canonical ``all_configurations`` keys."""
    wanted_low = {primary_module.lower()}
    for name in accessed_names:
        if name:
            wanted_low.add(name.lower())

    matched: Set[str] = set()
    for key, (m_def, cfg) in all_configurations.items():
        key_low = key.lower()
        def_low = (getattr(m_def, "short_name", "") or "").lower()
        cfg_low = (getattr(cfg, "short_name", "") or "").lower()
        if key_low in wanted_low or def_low in wanted_low or cfg_low in wanted_low:
            matched.add(key)
    matched.add(primary_module)
    return tuple(sorted(matched))


def compute_composite_fingerprint(
    *,
    generator_version: str,
    module_name: str,
    def_name: str,
    variant: Optional[str],
    variant_overrides: Optional[Dict[str, Any]],
    selected_chip: Optional[str],
    flat: bool,
    appl_source_dir: Optional[Path],
    ecu_resources: Optional[Dict[str, Any]],
    dependencies: Sequence[str],
    all_configurations: Dict[str, Tuple[Any, Any]],
    primary_pair: Tuple[Any, Any],
    template_files: Sequence[Path],
    extra_files: Sequence[Path] = (),
    all_module_names_signature: Optional[Sequence[str]] = None,
) -> Optional[str]:
    """Compute composite SHA-256 fingerprint across all module inputs & cross-module deps.

    Returns ``None`` if any tracked template or extra file is missing on disk.
    """
    h = hashlib.sha256()
    h.update(f"schema={CACHE_SCHEMA_VERSION}|gen={generator_version}|".encode("utf-8"))
    h.update(f"mod={module_name}|def={def_name}|var={variant or 'Default'}|".encode("utf-8"))
    h.update(f"chip={selected_chip or ''}|flat={int(flat)}|".encode("utf-8"))
    h.update(f"appl={str(appl_source_dir.resolve()) if appl_source_dir else ''}|".encode("utf-8"))

    if variant_overrides:
        h.update(b"vov:")
        for k in sorted(variant_overrides.keys()):
            h.update(f"{k}={variant_overrides[k]!r};".encode("utf-8"))

    h.update(b"|ecu:")
    h.update(hash_ecu_resources(ecu_resources).encode("utf-8"))

    if all_module_names_signature is not None:
        h.update(b"|mods:")
        h.update(",".join(sorted(all_module_names_signature)).encode("utf-8"))

    # Dependency module configurations
    h.update(b"|deps:")
    for dep in sorted(set(dependencies)):
        pair = all_configurations.get(dep)
        if pair is None and dep == module_name:
            pair = primary_pair
        h.update(dep.encode("utf-8"))
        h.update(b":")
        if pair is not None:
            h.update(hash_module_configuration(pair[0], pair[1]).encode("utf-8"))
        else:
            h.update(b"MISSING")
        h.update(b";")

    # Template & included macro files
    h.update(b"|tpls:")
    for fpath in sorted({Path(p).resolve() for p in template_files}, key=str):
        digest = _sha256_file(fpath)
        if digest is None:
            return None
        h.update(str(fpath).encode("utf-8"))
        h.update(b"=")
        h.update(digest.encode("utf-8"))
        h.update(b";")

    # Extra files (e.g., memorymap.json, chip YAML, outputs.json)
    if extra_files:
        h.update(b"|extra:")
        for fpath in sorted({Path(p).resolve() for p in extra_files}, key=str):
            digest = _sha256_file(fpath)
            if digest is None:
                return None
            h.update(str(fpath).encode("utf-8"))
            h.update(b"=")
            h.update(digest.encode("utf-8"))
            h.update(b";")

    return h.hexdigest()


def _cache_manifest_path(
    project_root: Path,
    module_name: str,
    out_module_dir: Path,
    variant: Optional[str],
    flat: bool,
) -> Path:
    scope = f"{module_name}|{out_module_dir.resolve()}|{variant or 'Default'}|{int(flat)}"
    scope_hash = hashlib.sha1(scope.encode("utf-8")).hexdigest()[:12]
    safe_mod = "".join(c if (c.isalnum() or c in ("_", "-")) else "_" for c in module_name)
    return Path(project_root) / CACHE_DIR_NAME / f"{safe_mod}_{scope_hash}.json"


def load_cache_entry(
    project_root: Optional[Path],
    module_name: str,
    out_module_dir: Path,
    variant: Optional[str],
    flat: bool,
) -> Optional[ModuleCacheEntry]:
    if project_root is None:
        return None
    manifest = _cache_manifest_path(project_root, module_name, out_module_dir, variant, flat)
    if not manifest.is_file():
        return None
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or data.get("schema_version") != CACHE_SCHEMA_VERSION:
            return None
        outputs = data.get("outputs")
        if not isinstance(outputs, dict) or not outputs:
            return None
        return ModuleCacheEntry(
            schema_version=int(data["schema_version"]),
            fingerprint=str(data["fingerprint"]),
            dependencies=tuple(data.get("dependencies") or ()),
            template_files=tuple(data.get("template_files") or ()),
            extra_files=tuple(data.get("extra_files") or ()),
            outputs={str(k): str(v) for k, v in outputs.items()},
            memmap_batch_generated=bool(data.get("memmap_batch_generated", False)),
        )
    except Exception:
        return None


def verify_cached_outputs(entry: ModuleCacheEntry) -> bool:
    """Ensure every recorded generated file still exists on disk with identical content."""
    if not entry.outputs:
        return False
    for path_str, expected_hash in entry.outputs.items():
        actual = _sha256_file(Path(path_str))
        if actual != expected_hash:
            return False
    return True


def save_cache_entry(
    project_root: Optional[Path],
    module_name: str,
    out_module_dir: Path,
    variant: Optional[str],
    flat: bool,
    entry: ModuleCacheEntry,
) -> None:
    if project_root is None:
        return
    manifest = _cache_manifest_path(project_root, module_name, out_module_dir, variant, flat)
    try:
        manifest.parent.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(
            {
                "schema_version": entry.schema_version,
                "fingerprint": entry.fingerprint,
                "dependencies": list(entry.dependencies),
                "template_files": list(entry.template_files),
                "extra_files": list(entry.extra_files),
                "outputs": entry.outputs,
                "memmap_batch_generated": entry.memmap_batch_generated,
            },
            indent=2,
            sort_keys=True,
        )
        # Atomic temp-file + replace write so concurrent workers never observe partial JSON
        fd, tmp_name = tempfile.mkstemp(dir=str(manifest.parent), prefix=".tmp_", suffix=".json")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(payload)
            os.replace(tmp_name, manifest)
        except Exception:
            try:
                os.unlink(tmp_name)
            except OSError:
                pass
            raise
    except Exception as exc:
        logger.debug("Could not write codegen cache manifest %s: %s", manifest, exc)
