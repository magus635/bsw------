"""Bind imported AUTOSAR implementation data to project MemMap EB templates.

Only load source metadata here. The EB pack selects modules, allocation
keywords, files and pragmas. It also owns the compatibility and error policy.
"""
from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

from ..core.model.configuration_model import override_layer
from .eb.renderer import Renderer
from .rte.eb_overlay import model_node


def _child(element: ET.Element, key: str) -> str:
    return (element.findtext("{*}" + key) or "").strip()


def _read_system(folder: Path) -> dict[str, Any]:
    methods = []
    implementations = []
    prototypes = set()
    for path in sorted(folder.rglob("*.arxml")):
        raw = path.read_bytes()
        if not any(key in raw for key in (b"SW-ADDR-METHOD", b"MEMORY-SECTION", b"SW-COMPONENT-PROTOTYPE")):
            continue
        tree = ET.fromstring(raw)
        for component in tree.iterfind(".//{*}SW-COMPONENT-PROTOTYPE"):
            if ref := _child(component, "TYPE-TREF"):
                prototypes.add(ref)
        if b"SW-ADDR-METHOD" not in raw and b"MEMORY-SECTION" not in raw:
            continue
        parents = {item: parent for parent in tree.iter() for item in parent}

        def ar_path(item: ET.Element) -> str:
            parts = []
            while item is not None:
                if name := _child(item, "SHORT-NAME"):
                    parts.append(name)
                item = parents.get(item)
            return "/" + "/".join(reversed(parts))

        for method in tree.iterfind(".//{*}SW-ADDR-METHOD"):
            methods.append({
                "ref": ar_path(method), "sectionType": _child(method, "SECTION-TYPE"),
                "policy": _child(method, "SECTION-INITIALIZATION-POLICY"),
            })
        for kind in ("BSW", "SWC"):
            for impl in tree.iterfind(".//{*}" + kind + "-IMPLEMENTATION"):
                consumption = impl.find("{*}RESOURCE-CONSUMPTION")
                if consumption is None:
                    continue
                artifacts = [
                    {"ref": ar_path(a), "category": _child(a, "CATEGORY"),
                     "label": _child(a, "ARTIFACT-DESCRIPTOR/{*}SHORT-LABEL")}
                    for a in impl.iterfind(".//{*}DEPENDENCY-ON-ARTIFACT")
                ]
                prefixes = {ar_path(p): p for p in consumption.iterfind(".//{*}SECTION-NAME-PREFIX")}
                sections = []
                for section in consumption.iterfind("{*}MEMORY-SECTIONS/{*}MEMORY-SECTION"):
                    prefix = prefixes.get(_child(section, "PREFIX-REF"))
                    sections.append({
                        "ref": ar_path(section), "name": _child(section, "SHORT-NAME"),
                        "symbol": _child(section, "SYMBOL"), "method": _child(section, "SW-ADDRMETHOD-REF"),
                        "alignment": _child(section, "ALIGNMENT"),
                        "prefix": _child(prefix, "SYMBOL") if prefix is not None else "",
                        "prefixRef": _child(section, "PREFIX-REF"),
                        "implementedIn": _child(prefix, "IMPLEMENTED-IN-REF") if prefix is not None else "",
                    })
                if sections:
                    implementations.append({
                        "kind": kind, "ref": ar_path(impl), "behavior": _child(impl, "BEHAVIOR-REF"),
                        "artifacts": artifacts,
                        "sections": sections,
                    })
    return {"methods": methods, "implementations": implementations, "prototypes": sorted(prototypes)}


def _read_packages(folder: Path, configs: dict[str, Any]) -> list[dict[str, Any]]:
    packages = []
    for path in sorted(folder.glob("*/module.json")):
        package = json.loads(path.read_text(encoding="utf-8-sig"))
        module = package.get("module")
        definition = getattr(configs[module][1], "definition_ref", None) if module in configs else None
        active = module in configs and (not definition or package.get("definition") == definition)
        impl = (package.get("origin") or {}).get("implementation") or {}
        packages.append({
            "module": module, "library": path.parent.name, "active": active,
            "definition": package.get("definition", ""),
            "ref": impl.get("ar_path", ""), "sections": impl.get("memory_sections", []),
            "artifacts": impl.get("required_artifacts", []),
        })
    return packages


def _make_engine(pack: Path, source: Path, configs: dict[str, Any],
                 variant: str | None, overrides: dict | None) -> Renderer:
    engine = Renderer(strict=True, template_dir=pack, include_search_paths=[pack, pack.parent])
    directories = {}
    projects = list(source.glob("*.dpa"))
    if len(projects) == 1:
        project = json.loads(projects[0].read_text(encoding="utf-8-sig"))
        directories = project.get("directories") or {}
    data = _read_system(source / directories.get("system", "system"))
    data["packages"] = _read_packages(source / directories.get("modules", "modules") / "davinci", configs)
    data["modules"] = sorted(configs)
    engine.symbol_table.register_module("MemMapInput", model_node("MemMapInput", data))
    layer = override_layer(variant) if variant else None
    for name in ("MemMap", "vLinkGen", "Os", "EcuC"):
        if name in configs:
            definition, cfg = configs[name]
            values = (getattr(cfg, "variant_overrides", {}) or {}).get(layer) if layer else None
            if name == "MemMap" and overrides:
                values = overrides
            engine.load_module(definition, cfg, variant=variant, variant_overrides=values)
    return engine


def find_pack(root: Path | None, package: str | None = None) -> Path | None:
    """A project must explicitly opt into the batch via MemMap_Files.m."""
    if root is not None:
        for name in dict.fromkeys((package, "MemMap")):
            if name and (Path(root) / name / "MemMap_Files.m").is_file():
                return Path(root) / name
    return None


def _user_file(source: Path, relative: str) -> str:
    path = (source / relative.replace("\\", "/")).resolve()
    if not path.is_relative_to(source.resolve()):
        raise ValueError(f"MemMap user file is outside the project: {relative}")
    return path.read_text(encoding="utf-8-sig")


def render_headers(pack: Path, source: Path, configs: dict[str, Any],
                   variant: str | None = None, overrides: dict | None = None, *,
                   compiler: str = "ads") -> dict[str, str]:
    """Render the project's EB file plan, then each declared header in memory.

    Each line is a destination and an opaque EB record separated by '|'.
    A template may instead select one exclusive renderer using an @ record.
    The Python adapter neither sorts sections nor interprets allocation data.
    """
    engine = _make_engine(pack, source, configs, variant, overrides)
    fields = {"PreConfig": "", "PostConfig": "", "Compiler": compiler}

    def render(template: Path, code: str, **context: str) -> str:
        return engine.render(code, module_name="MemMapInput", template_file=str(template),
                             initial_variables={**fields, **context})

    manifest = pack / "MemMap_Files.m"
    plan = render(manifest, manifest.read_text(encoding="utf-8-sig"))
    headers: dict[str, list[str]] = {}
    seen: dict[str, str] = {}
    for line in plan.splitlines():
        if not line.strip():
            continue
        name, sep, payload = line.strip().partition("|")
        if not sep or not payload:
            raise ValueError(f"Invalid entry in {manifest.name}: {line}")
        if name in ("@PreConfig", "@PostConfig"):
            fields[name[1:]] = _user_file(source, payload)
            continue
        if not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*\.h", name):
            raise ValueError(f"Invalid MemMap header name: {name}")
        if seen.setdefault(name.casefold(), name) != name:
            raise ValueError(f"Case-insensitive MemMap header collision: {name}")
        records = headers.setdefault(name, [])
        if records and (payload.startswith("@") or records[0].startswith("@")):
            raise ValueError(f"Multiple templates selected for {name}")
        records.append(payload)

    template = pack / "MemMap_Render.m"
    code = template.read_text(encoding="utf-8-sig")
    outputs = {}
    for name, rows in headers.items():
        content = render(template, code, FileName=name, Records=" ".join(rows))
        if not content.strip():
            raise ValueError(f"Empty MemMap template output for {name}")
        outputs[name] = content
    return outputs
