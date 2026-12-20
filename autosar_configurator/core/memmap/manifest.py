"""
MemMap generation manifest (SHA-256 sync check and header ownership registry).

Tracks SHA-256 digests of source templates, configuration inputs, and generated
``gen/MemMap/include/*.h`` outputs so stale generated artifacts are detected by
content hash rather than fragile filesystem timestamps.  Also records explicit
``owners`` for MemMap header basenames that intentionally live outside ``gen/``.
"""
import hashlib
import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

MANIFEST_SCHEMA = 1


def manifest_path(base: Path) -> Path:
    return base / "gen" / "MemMap" / "manifest.json"


def hash_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _rel_posix(path: Path, base: Path) -> str:
    try:
        return path.resolve().relative_to(base.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def build_manifest(
    base: Path,
    template_dir: Optional[Path] = None,
    config_files: Iterable[Path] = (),
    output_files: Iterable[Path] = (),
    owners: Optional[Dict[str, Dict[str, str]]] = None,
) -> Dict[str, Any]:
    """Build a JSON-serializable manifest recording SHA-256 hashes and ownership."""
    templates: Dict[str, str] = {}
    if template_dir is not None and template_dir.is_dir():
        for f in sorted(template_dir.rglob("*")):
            if f.is_file() and f.suffix.lower() in (".m", ".tpl", ".txt", ".json"):
                templates[_rel_posix(f, base)] = hash_file(f)

    configs: Dict[str, str] = {}
    for f in sorted(config_files, key=lambda p: str(p)):
        if f.is_file():
            configs[_rel_posix(f, base)] = hash_file(f)

    outputs: Dict[str, str] = {}
    for f in sorted(output_files, key=lambda p: str(p)):
        if f.is_file():
            outputs[_rel_posix(f, base)] = hash_file(f)

    return {
        "schema": MANIFEST_SCHEMA,
        "templates": templates,
        "configs": configs,
        "outputs": outputs,
        "owners": dict(owners or {}),
    }


def save_manifest(manifest: Dict[str, Any], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def load_manifest(path: Path) -> Optional[Dict[str, Any]]:
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else None
    except (OSError, ValueError):
        return None


def verify_manifest(base: Path, path: Optional[Path] = None) -> List[str]:
    """Compare current template/config/output SHA-256 hashes against ``manifest.json``.

    Returns a list of human-readable drift messages (empty when completely in sync
    or when no manifest file exists).
    """
    mpath = path or manifest_path(base)
    data = load_manifest(mpath)
    if data is None:
        return []
    issues: List[str] = []
    for section, label in (("templates", "模板"), ("configs", "配置"), ("outputs", "生成文件")):
        entries = data.get(section) or {}
        if not isinstance(entries, dict):
            continue
        for rel, expected_sha in sorted(entries.items()):
            target = base / rel
            if not target.is_file():
                issues.append(f"MemMap 清单中的{label}已缺失：{rel}")
                continue
            try:
                actual_sha = hash_file(target)
            except OSError:
                issues.append(f"MemMap 清单中的{label}无法读取：{rel}")
                continue
            if actual_sha != expected_sha:
                issues.append(f"MemMap {label}已变更但未同步重新生成：{rel}")
    return issues


def load_owners(base: Path, path: Optional[Path] = None) -> Dict[str, Dict[str, str]]:
    """Return the normalized ``{basename_lower: {owner, role}}`` ownership map."""
    data = load_manifest(path or manifest_path(base))
    if not data or not isinstance(data.get("owners"), dict):
        return {}
    out: Dict[str, Dict[str, str]] = {}
    for name, meta in data["owners"].items():
        if isinstance(meta, dict) and isinstance(meta.get("owner"), str):
            out[name.lower()] = {
                "owner": meta["owner"].replace("\\", "/").strip("/"),
                "role": str(meta.get("role") or "unknown"),
            }
    return out
