"""Shared project inputs for startup code, memory sections and linker generation."""
from copy import copy
from types import SimpleNamespace
from typing import Optional

from ..core.hardware.ecu_resource_resolver import chip_for_project
from ..core.memmap.config import MemoryMapConfig, config_path, load_config
from ..core.memmap.generators import ADS, compiler as compiler_entry
from ..core.memmap.session import project_dir


def project_layout(project) -> Optional[MemoryMapConfig]:
    layout = getattr(project, "memory_map_config", None)
    if layout is not None:
        return layout
    root = project_dir(project)
    if root is not None:
        path = config_path(root)
        if path.is_file():
            return load_config(path)
    return None


def validate_layout_chip(layout, selected, chip):
    """A MemMap-only project can have a selected chip without a YAML definition."""
    if selected and chip is not None and chip.name != selected:
        raise ValueError(f"selected_chip={selected!r} conflicts with chip definition {chip.name}")
    name = selected or getattr(chip, "name", None)
    if name and layout and layout.chip and layout.chip != name:
        raise ValueError(f"memorymap.json chip={layout.chip} conflicts with selected chip {name}")


def project_startup_inputs(project, *, require_chip=True):
    chip = getattr(project, "chip_definition", None)
    selected = getattr(project, "selected_chip", None)
    if chip is None and selected:
        chip = chip_for_project(project, strict=True)[1]
    if require_chip and selected and chip is None:
        raise ValueError(f"Cannot resolve selected_chip={selected!r} to a matching chip definition")
    layout = project_layout(project)
    validate_layout_chip(layout, selected, chip)
    return chip, layout


def memmap_compiler(layout: Optional[MemoryMapConfig], requested: Optional[str] = None) -> str:
    """Keep explicit legacy API values, but never override a conflicting saved selection."""
    if layout is None or "compiler" not in layout.options:
        return requested or ADS
    key = compiler_entry(layout.options["compiler"]).key
    if requested and requested.lower() != key:
        raise ValueError(f"MemMap compiler {requested} conflicts with memorymap.json compiler {key}")
    return key


def startup_variant(project):
    """Apply the active parameter layer without mutating live ECUC objects."""
    from ..core.model.configuration_model import override_layer

    layer = override_layer(getattr(project, "active_variant", None))
    explicit = getattr(project, "vbrs_overrides", None)
    if not layer and not explicit:
        return project
    managers = dict(project.module_managers)

    def project_container(node, values):
        result = copy(node)
        result.parameter_values = dict(node.parameter_values)
        for key, parameter in node.parameter_values.items():
            path = f"{node.get_path()}.{key}"
            if path not in values and not node.parent:
                path = f"{node.short_name}.{key}"
            if path in values:
                result.parameter_values[key] = copy(parameter)
                result.parameter_values[key].value = values[path]
        result.sub_containers = [project_container(c, values) for c in node.sub_containers]
        return result

    for name in ("vBRS", "vBaseEnv", "Os", "EcuC"):
        cfg = getattr(managers.get(name), "configuration", None)
        values = dict(getattr(cfg, "variant_overrides", {}).get(layer, {}))
        if name == "vBRS" and explicit:
            values.update(explicit)
        if values and cfg:
            managers[name] = SimpleNamespace(configuration=SimpleNamespace(
                containers=[project_container(c, values) for c in cfg.containers]))
    result = copy(project)
    result.module_managers = managers
    return result


def vbrs_template_variables(generator, *, header_only=False) -> dict:
    """Expose the same validated core records to opt-in EB packs and platform output."""
    from .platform_gen import resolve_vbrs_inputs, validate_vbrs_header

    modules = {name: SimpleNamespace(configuration=cfg)
               for name, (_, cfg) in generator.all_configurations.items()}
    modules["vBRS"] = SimpleNamespace(configuration=generator.configuration)
    project = SimpleNamespace(
        active_variant=generator.variant_name, vbrs_overrides=generator.variant_overrides,
        selected_chip=generator.selected_chip, chip_definition=generator._resolve_chip_definition(strict=True),
        memory_map_config=generator._resolve_memory_map_config(), module_managers=modules,
    )
    if header_only:
        validate_vbrs_header(project)
        return {}
    inputs = resolve_vbrs_inputs(project)
    cores = inputs["cores"]
    return {
        "StartupOsCoreCount": len(cores) if inputs["has_os_mapping"] else 0,
        "StartupCores": " ".join(f"{logical}:{physical}:{int(asr)}:{size}"
                                 for logical, physical, asr, size in cores),
        "StartupFlagIds": " ".join(map(str, inputs["used_cores"])),
        "StartupUsedIds": "," + ",".join(map(str, inputs["core_ids"])) + ",",
        "StartupPhysicalCore": cores[0][1],
        "StartupStackSize": cores[0][3],
        "StartupHwVersion": inputs["hw_version"],
    }
