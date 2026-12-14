"""Read-only chip identity snapshots and deterministic multi-evidence matching.

This module neither registers packages nor applies selectors/resources. A manifest
condition is identity evidence only, never proof that its definition can load.
"""
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Optional, Tuple

import yaml

from .chip_database import ChipDefinition
from .tresos_properties_parser import TresosPropertiesParser, parse_chip_name


@dataclass(frozen=True)
class ChipCandidate:
    chip: ChipDefinition
    source: str = "library"
    path: str = ""
    condition: str = ""
    definition_path: str = ""


@dataclass(frozen=True)
class ChipIdentityResult:
    status: str
    chip: Optional[ChipDefinition]
    candidates: Tuple[ChipCandidate, ...]
    evidence: Tuple[str, ...] = ()
    diagnostics: Tuple[str, ...] = ()
    level: str = ""


def _text(value) -> str:
    return str(value or "").strip().casefold()


def _same_identity(a: ChipDefinition, b: ChipDefinition) -> bool:
    a_name, b_name = parse_chip_name(a.name), parse_chip_name(b.name)
    return (_text(a_name.name) == _text(b_name.name)
            and _text(a.package or a_name.package) == _text(b.package or b_name.package)
            and (not a.derivative_uuid or not b.derivative_uuid
                 or _text(a.derivative_uuid) == _text(b.derivative_uuid)))


def resolve_chip_identity(candidates: Iterable[ChipCandidate], *, derivative_uuid=None,
                          vector_derivative_id=None, name=None) -> ChipIdentityResult:
    """Collect all levels; ambiguity/conflicting valid evidence never falls back."""
    priority = {"project": 0, "library": 1, "resource": 2, "manifest": 3}
    ordered = tuple(sorted(candidates, key=lambda c: (
        _text(c.chip.name), _text(c.chip.derivative_uuid),
        priority.get(c.source, 4), c.path, c.condition, c.definition_path)))
    groups = []
    for candidate in ordered:
        # Compare every copy: a missing UUID must not bridge two conflicting UUIDs.
        group = next((g for g in groups if all(_same_identity(c.chip, candidate.chip) for c in g)), None)
        if group is None:
            groups.append([candidate])
        else:
            group.append(candidate)

    uuid, vector, raw_name = _text(derivative_uuid), _text(vector_derivative_id), _text(name)
    normalized = parse_chip_name(str(name or ""))
    full_name, model = _text(normalized.name), _text(normalized.model)
    layers = []
    predicates = [
        ("uuid", lambda c: bool(uuid) and _text(c.derivative_uuid) == uuid),
        ("vector", lambda c: bool(vector) and vector in {
            _text(c.vector_derivative_id), _text(c.metadata.get("vector_derivative_id")),
            *(_text(a) for a in c.aliases)}),
        ("name", lambda c: bool(raw_name) and (bool(normalized.package) or not normalized.model)
         and _text(parse_chip_name(c.name).name) == full_name),
        ("model", lambda c: bool(model) and _text(parse_chip_name(c.name).model) == model),
    ]
    evidence = []
    for level, predicate in predicates:
        matches = {index for index, group in enumerate(groups) if any(predicate(c.chip) for c in group)}
        if matches:
            layers.append((level, matches))
            for index in sorted(matches):
                for candidate in groups[index]:
                    evidence.append(f"{level}: {candidate.chip.name} ({candidate.source}: {candidate.path})")
    if not layers:
        return ChipIdentityResult("unmatched", None, ordered, diagnostics=(
            f"No matching chip identity: uuid={derivative_uuid!r}, vector={vector_derivative_id!r}, name={name!r}",))
    level, top = layers[0]
    if len(top) != 1:
        return ChipIdentityResult("ambiguous", None, ordered, tuple(evidence),
                                  (f"Ambiguous chip identity at {level}; no fallback applied",), level)
    winner = next(iter(top))
    # A broad lower model match may include other packages; that does not erase
    # an explicit full identity. A different valid evidence excludes the winner.
    if any(winner not in matches for _, matches in layers[1:]):
        return ChipIdentityResult("ambiguous", None, ordered, tuple(evidence),
                                  ("Conflicting chip identity evidence",), level)
    chosen = min(groups[winner], key=lambda c: (priority.get(c.source, 4), c.path))
    return ChipIdentityResult("matched", chosen.chip, ordered, tuple(evidence), level=level)


_CHIP_SCHEMA_KEYS = frozenset({
    "family", "package", "ports", "ecu_resources", "derivative_uuid",
    "vector_derivative_id", "aliases", "selectors", "resources",
    "memory_regions", "can_resources", "adc_resources", "spi_resources", "intc_sources",
})


def _iter_candidate_files(root: Path):
    """Yield bounded, deterministic candidate files from known chip/resource/plugin locations."""
    seen: set[Path] = set()

    def _emit(path: Path):
        if not path.is_file():
            return
        try:
            resolved = path.resolve()
        except OSError:
            return
        if resolved not in seen:
            seen.add(resolved)
            yield path

    def _glob_sorted(directory: Path, pattern: str):
        if not directory.is_dir():
            return
        for path in sorted(directory.glob(pattern), key=lambda p: p.as_posix()):
            yield from _emit(path)

    # 1. Top-level files of root
    yield from _emit(root / "module.json")
    for pattern in ("*.properties", "*.yaml", "*.yml"):
        yield from _glob_sorted(root, pattern)

    # 2. root / "chips"
    chips_dir = root / "chips"
    for pattern in ("*.yaml", "*.yml"):
        yield from _glob_sorted(chips_dir, pattern)

    # 3. Direct resource/ and package-backed autosar/ under root
    res_dir = root / "resource"
    yield from _glob_sorted(res_dir, "*.properties")
    yield from _glob_sorted(res_dir, "*/*.properties")
    if (root / "plugin.xml").is_file() or (root / "module.json").is_file():
        yield from _glob_sorted(root / "autosar", "*.arxml")

    # 4. Known plugin container roots
    plugin_containers = (
        root,
        root / "plugins",
        root / "Def" / "plugins",
        root / "Define" / "EbPlugins" / "eclipse",
        root / "Define" / "EbPlugins" / "eclipse" / "plugins",
        root / "modules" / "eb",
        root / "modules" / "davinci",
    )
    for container in plugin_containers:
        if not container.is_dir():
            continue
        for child in sorted(container.iterdir(), key=lambda p: p.as_posix()):
            if not child.is_dir():
                continue
            yield from _emit(child / "module.json")
            child_res = child / "resource"
            yield from _glob_sorted(child_res, "*.properties")
            yield from _glob_sorted(child_res, "*/*.properties")
            if (child / "plugin.xml").is_file() or (child / "module.json").is_file():
                yield from _glob_sorted(child / "autosar", "*.arxml")

    # 5. SIP component resource directories
    for sip_group in ("Components", "DemoComponents"):
        group_dir = root / sip_group
        if not group_dir.is_dir():
            continue
        for comp in sorted(group_dir.iterdir(), key=lambda p: p.as_posix()):
            comp_res = comp / "GeneratorMsr" / "resource"
            if comp_res.is_dir():
                for path in sorted(comp_res.rglob("*.properties"), key=lambda p: p.as_posix()):
                    yield from _emit(path)


def collect_chip_candidates(project=None, *, source_dirs=(), chip_database=None):
    """Read project copies, library, explicit resource roots and manifest conditions."""
    from .chip_database import ChipDatabase, get_default_chip_database
    from .project_chip_store import ProjectChipStore

    candidates, diagnostics = [], []
    db = chip_database or getattr(project, "chip_database", None) or get_default_chip_database()
    for name in db.list_chips():
        chip = db.get_chip(name)
        if chip is not None:
            path = (Path(db.data_dir) / f"{name}.yaml").as_posix() if db.data_dir else ""
            candidates.append(ChipCandidate(chip, "library", path))
    project_path = getattr(project, "path", None)
    if project_path:
        root = Path(project_path)
        store = ProjectChipStore(root.parent if root.suffix == ".dpa" else root)
        for name in store.list_names():
            chip = store.load(name)
            if chip is not None:
                candidates.append(ChipCandidate(chip, "project", store.path_for(name).as_posix()))
    seen = set()
    for root in sorted({Path(p) for p in source_dirs}, key=lambda p: p.as_posix()):
        if not root.is_dir():
            continue
        for path in _iter_candidate_files(root):
            if path.resolve() in seen:
                continue
            seen.add(path.resolve())
            try:
                if path.suffix.lower() == ".properties":
                    props = TresosPropertiesParser().parse_file(path)
                    identities = []
                    filename = parse_chip_name(path.stem)
                    if filename.model:
                        identities.append(filename.name)
                    declared = props.properties.get("Resource.SupportProcessor")
                    if declared and not identities:
                        identities.extend(declared if isinstance(declared, list) else [declared])
                    elif declared and not isinstance(declared, list) and str(declared) not in identities:
                        identities.append(str(declared))
                    if (not identities and path.parent.parent.name.casefold() == "resource"
                            and parse_chip_name(path.parent.name).model):
                        identities.append(path.parent.name)
                    if not identities:
                        diagnostics.extend(props.diagnostics)
                    for identity in dict.fromkeys(str(v) for v in identities):
                        tokens = parse_chip_name(identity)
                        candidates.append(ChipCandidate(ChipDefinition(tokens.name, package=tokens.package),
                                                        "resource", path.as_posix()))
                elif path.name == "module.json":
                    data = json.loads(path.read_text(encoding="utf-8"))
                    for entry in data.get("files", []):
                        if not isinstance(entry, dict):
                            continue
                        for condition in entry.get("chips", []):
                            tokens = parse_chip_name(condition)
                            candidates.append(ChipCandidate(
                                ChipDefinition(tokens.name, package=tokens.package), "manifest", path.as_posix(),
                                str(condition), (path.parent / entry["path"]).as_posix()))
                elif path.suffix.lower() == ".arxml" and "autosar" in {p.casefold() for p in path.parts}:
                    tokens = parse_chip_name(path.stem)
                    if tokens.model:
                        candidates.append(ChipCandidate(ChipDefinition(tokens.name, package=tokens.package),
                                                        "resource", path.as_posix()))
                elif path.suffix.lower() in (".yaml", ".yml"):
                    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
                    if isinstance(raw, dict) and raw.get("name") and (_CHIP_SCHEMA_KEYS & set(raw.keys())):
                        chip = ChipDatabase()._load_chip_from_yaml(path)
                        if chip is not None:
                            candidates.append(ChipCandidate(chip, "resource", path.as_posix()))
            except (OSError, ValueError, TypeError, KeyError, yaml.YAMLError) as exc:
                diagnostics.append(f"Chip identity source {path}: {exc}")
    return tuple(candidates), tuple(diagnostics)


def preview_chip_identity(project=None, *, source_dirs=(), chip_database=None,
                          derivative_uuid=None, vector_derivative_id=None, name=None) -> ChipIdentityResult:
    """Read-only pre-registration entry point for imports and conditional candidates."""
    candidates, diagnostics = collect_chip_candidates(project, source_dirs=source_dirs, chip_database=chip_database)
    result = resolve_chip_identity(candidates, derivative_uuid=derivative_uuid,
                                   vector_derivative_id=vector_derivative_id, name=name)
    selected = getattr(project, "selected_chip", None)
    if selected and result.status != "unmatched":
        selected_chip = next((c.chip for c in candidates if _text(c.chip.name) == _text(selected)),
                             ChipDefinition(selected))
        if result.chip is None or not _same_identity(selected_chip, result.chip):
            return ChipIdentityResult("ambiguous", None, result.candidates + (
                ChipCandidate(selected_chip, "selected", str(getattr(project, "path", ""))),),
                result.evidence, diagnostics + result.diagnostics + (
                    f"Source chip identity conflicts with selected chip {selected}",), result.level)
    return ChipIdentityResult(result.status, result.chip, result.candidates, result.evidence,
                              diagnostics + result.diagnostics, result.level)
