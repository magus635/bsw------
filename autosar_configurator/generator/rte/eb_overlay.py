"""Expose the RTE workbench's resolved model to project EB templates.

Rte_Files.m is a template too. Each non-blank output line is a template
path, a destination and optionally a model node path and/or "preserve".
Only this adapter knows about files. The EB templates own the file set,
the per-file selection and all emitted code.
"""
from dataclasses import fields, is_dataclass
from pathlib import Path
import re
from typing import Any, List, Optional

from ..eb.renderer import Renderer
from ..eb.symbol_table import ConfigurationNode
from .model import RtePreviewFile, RteProjectModel


def project_manifest(project: Any) -> Optional[Path]:
    """Resolve the EB pack for non-UI callers using the project's configured paths."""
    from ...core import project_paths

    if not getattr(project, "path", None):
        return None
    overlay, _ = project_paths.template_sources(project, "Rte")
    return find_manifest(overlay, project_paths.package_dir_name(project, "Rte"))


def find_manifest(root: Optional[Path], package: Optional[str]) -> Optional[Path]:
    if root is not None and Path(root).is_dir():
        for name in dict.fromkeys((package, "Rte")):
            if not name:
                continue
            for folder in Path(root).iterdir():
                file = folder / "Rte_Files.m"
                if folder.name.casefold() == name.casefold() and file.is_file():
                    return file
    return None


def model_node(name: str, value: Any, parent: Optional[ConfigurationNode] = None,
               index: int = 0) -> ConfigurationNode:
    """Project dataclasses, sequences and scalar values without interpreting fields."""
    path = f"{parent.path if parent else ''}/{name}"
    if is_dataclass(value):
        items = ((f.name, getattr(value, f.name)) for f in fields(value))
    elif isinstance(value, dict):
        items = value.items()
    elif isinstance(value, (tuple, list)):
        items = ((f"item{i}", item) for i, item in enumerate(value))
    else:
        if isinstance(value, bool):
            value = "true" if value else "false"
        return ConfigurationNode(name, "parameter", path, value="" if value is None else value, index=index)
    node = ConfigurationNode(name, "container" if parent else "module", path, index=index)
    for i, (key, item) in enumerate(items):
        node.add_child(model_node(str(key), item, node, i))
    return node


def _renderer(root: Path, model: RteProjectModel, project: Any, modules: tuple) -> Renderer:
    """Give the EB runtime the workbench data and the required ECUC modules."""
    from ...core.model.configuration_model import override_layer

    engine = Renderer(strict=True, template_dir=root)
    engine.symbol_table.register_module("RteModel", model_node("RteModel", model))
    variant = getattr(project, "active_variant", None)
    layer = override_layer(variant) if variant else None
    for name in modules:
        manager = (getattr(project, "module_managers", None) or {}).get(name)
        if getattr(manager, "module_def", None) and getattr(manager, "configuration", None):
            cfg = manager.configuration
            overrides = (getattr(cfg, "variant_overrides", None) or {}).get(layer) if layer else None
            engine.load_module(manager.module_def, cfg, variant=variant, variant_overrides=overrides)
    return engine


def render_project_memmap(project: Any, compiler: str) -> Optional[str]:
    """The MemMap stage owns Rte_MemMap.h, including when Rte uses EB."""
    from .extractor import RteModelExtractor

    if "Rte" not in (getattr(project, "module_managers", None) or {}):
        return None
    manifest = project_manifest(project)
    if manifest is None:
        return None
    source = manifest.with_name("Rte_MemMap.m")
    if not source.is_file():
        return None
    model, report = RteModelExtractor.extract(project)
    if model is None or not report.ok:
        raise ValueError("; ".join(report.errors) or "Missing RTE memory map model")
    engine = _renderer(source.parent, model, project, ("Os", "MemMap", "vLinkGen"))
    content = engine.render(source.read_text(encoding="utf-8-sig"), module_name="RteModel",
                            initial_variables={"Compiler": compiler}, template_file=str(source))
    if not content.strip():
        raise ValueError(f"Empty RTE MemMap template output from {source}")
    return content


def render_files(manifest: Path, model: RteProjectModel, output: Path, *,
                 contract_only: bool, include_phase2_3: bool, generate_type_stub: bool,
                 project: Any = None) -> List[RtePreviewFile]:
    """Render and validate the whole set in memory for both preview and generate."""
    root = manifest.parent.resolve()
    engine = _renderer(root, model, project, ("Rte", "Os", "EcuC"))
    flags = {
        "ContractOnly": int(contract_only), "IncludePhase23": int(include_phase2_3),
        "GenerateType": int(generate_type_stub),
    }
    sources = {}

    def render(source: Path, context: str = "") -> str:
        if source not in sources:
            sources[source] = source.read_text(encoding="utf-8-sig")
        try:
            return engine.render(sources[source], module_name="RteModel", context_path=context,
                                 initial_variables=flags, template_file=str(source),
                                 ecu_resources=getattr(project, "ecu_resources", None))
        except Exception as exc:
            raise ValueError(f"{source.name} ({context or 'RteModel'}): {exc}") from exc

    files = []
    seen = set()
    for line in render(manifest).splitlines():
        parts = line.split()
        if not parts:
            continue
        preserve = parts[-1] == "preserve"
        if preserve:
            parts.pop()
        if len(parts) not in (2, 3):
            raise ValueError(f"Invalid {manifest.name} entry: {line}")
        source, dest = parts[:2]
        context = parts[2] if len(parts) == 3 else ""
        template = (root / source).resolve()
        target = output / dest
        if (not template.is_relative_to(root) or not template.is_file()
                or not re.fullmatch(r"(?:include/(?:Components/)?\w+\.h|src/\w+\.c)", dest)
                or not target.resolve().is_relative_to(output.resolve())):
            raise ValueError(f"Invalid RTE template or output path: {line}")
        if dest.casefold() in seen:
            raise ValueError(f"Duplicate RTE output: {dest}")
        seen.add(dest.casefold())
        if context and (not context.startswith("/RteModel/") or not engine.symbol_table.get_by_path(context)):
            raise ValueError(f"Unknown RTE model node: {context}")
        previous = target.read_text(encoding="utf-8", errors="replace") if target.is_file() else None
        if preserve and previous is not None:
            content, status = previous, "preserved"
        else:
            content = render(template, context)
            if not content.strip():
                raise ValueError(f"Empty RTE output: {dest}")
            status = "new" if previous is None else "unchanged" if content == previous else "updated"
        files.append(RtePreviewFile(dest.split("/", 1)[1], target, content, status,
                                    "stub" if preserve else "overlay"))
    if not files:
        raise ValueError(f"No outputs selected by {manifest.name}")
    return files
