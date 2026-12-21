"""Shared project inputs for startup code, memory sections and linker generation."""
from copy import copy
from dataclasses import dataclass
from pathlib import Path
import re
from types import SimpleNamespace
from typing import Dict, List, Optional, Sequence, Tuple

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


_BUILTIN_VLINKGEN_OUTPUTS = frozenset({"vlinkgen_cfg.h", "vlinkgen_lcfg.h", "vlinkgen_lcfg.c"})
_VLG_MAJOR_RE = re.compile(r"#\s*define\s+VLINKGEN_CFG_MAJOR_VERSION\s+\(?(\d+)[uUlL]*\)?")
_VLG_MINOR_RE = re.compile(r"#\s*define\s+VLINKGEN_CFG_MINOR_VERSION\s+\(?(\d+)[uUlL]*\)?")


@dataclass(frozen=True)
class StartupContractReport:
    """Summary of project EB template vs built-in vLinkGen startup contract alignment."""

    errors: Tuple[str, ...] = ()
    vbrs_outputs: Tuple[str, ...] = ()
    vlinkgen_outputs: Tuple[str, ...] = ()
    vlinkgen_template_version: Optional[Tuple[int, int]] = None
    is_64bit_mode: bool = False

    @property
    def ok(self) -> bool:
        return not self.errors


def _ar_leaf(ref: Optional[str]) -> str:
    return ref.rsplit("/", 1)[-1] if ref else ""


def _discover_module_template_outputs(project, module_name: str) -> Tuple[List[str], List[Path]]:
    """Inspect EB template outputs that ``CodeGenerator`` would render for ``module_name``."""
    if project is None or not getattr(project, "path", None):
        return [], []
    from ..core import project_paths
    from ..core.model.configuration_model import EcucModuleConfiguration
    from ..core.model.definition_model import EcucModuleDef
    from .generator import CodeGenerator

    overlay_root, pkg_tpl = project_paths.template_sources(project, module_name)
    pkg_dir_name = project_paths.package_dir_name(project, module_name)
    if not ((overlay_root and overlay_root.is_dir()) or (pkg_tpl and pkg_tpl.is_dir())):
        return [], []

    mgr = (getattr(project, "module_managers", None) or {}).get(module_name)
    mdef = getattr(mgr, "module_def", None) or EcucModuleDef(module_name, definition_ref=f"/MICROSAR/{module_name}")
    cfg = getattr(mgr, "configuration", None) or EcucModuleConfiguration(
        module_name, definition_ref=f"/MICROSAR/{module_name}"
    )
    gen = CodeGenerator(
        mdef,
        cfg,
        project_template_dir=overlay_root,
        package_template_dir=pkg_tpl,
        package_dir_name=pkg_dir_name,
        variant_name=getattr(project, "active_variant", None),
        project_root=project_paths.project_root(project),
        ecu_resources={},
    )
    outputs: List[str] = []
    paths: List[Path] = []
    for t_info in gen._discover_template_types(module_name):
        out_name = t_info.get("output_name") or f"{module_name}_{t_info['type']}"
        outputs.append(out_name)
        orig = t_info.get("original_path")
        if orig:
            paths.append(Path(orig))
    return outputs, paths


def vlinkgen_64bit_mode(project_or_cfg) -> bool:
    """Return True when ``vLinkGenGeneral/vLinkGen64BitMemoryMode`` is enabled."""
    if project_or_cfg is None:
        return False
    if hasattr(project_or_cfg, "containers"):
        vlg_cfg = project_or_cfg
    else:
        mgr = (getattr(project_or_cfg, "module_managers", None) or {}).get("vLinkGen")
        vlg_cfg = getattr(mgr, "configuration", None)
    if vlg_cfg is None:
        return False
    for cont in getattr(vlg_cfg, "containers", None) or ():
        if cont.short_name == "vLinkGenGeneral" or _ar_leaf(getattr(cont, "definition_ref", None)) == "vLinkGenGeneral":
            p = (getattr(cont, "parameter_values", None) or {}).get("vLinkGen64BitMemoryMode")
            if p is None:
                return False
            val = getattr(p, "value", p)
            if isinstance(val, bool):
                return val
            return str(val).strip().lower() in ("true", "1")
    return False


def _template_minor_version(paths: Sequence[Path]) -> Optional[Tuple[int, int]]:
    """Extract ``(MAJOR, MINOR)`` macro version from a ``vLinkGen_Cfg.h`` template if present."""
    for path in paths:
        if not path.is_file():
            continue
        name = path.name.lower()
        if not (name.startswith("vlinkgen_cfg.h")):
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        m_maj = _VLG_MAJOR_RE.search(text)
        m_min = _VLG_MINOR_RE.search(text)
        if m_maj and m_min:
            return int(m_maj.group(1)), int(m_min.group(1))
    return None


def inspect_vlinkgen_startup_contract(
    project, *, generate_init_tables: bool
) -> StartupContractReport:
    """Inspect vLinkGen/vBRS template outputs and 64-bit mode compatibility."""
    if not generate_init_tables or project is None:
        return StartupContractReport()

    errors: List[str] = []
    is_64bit = vlinkgen_64bit_mode(project)
    if is_64bit:
        errors.append(
            "vLinkGenGeneral/vLinkGen64BitMemoryMode=true，与内置 vLinkGen 2.19（仅支持 32 位 uint32 初始化表）不兼容"
        )

    vbrs_outputs, _ = _discover_module_template_outputs(project, "vBRS")
    if vbrs_outputs and "vBrsCfg.h" not in vbrs_outputs:
        errors.append(
            "启动契约冲突：内置 vLinkGen 2.19 初始化表要求 #include \"vBrsCfg.h\" 及 vBrs_Lcfg.c，"
            f"但当前工程 vBRS 模板仅输出 {', '.join(sorted(vbrs_outputs))}（缺少 vBrsCfg.h）。"
            "请切换到标准 vBRS 模板包、移除两文件覆盖模板，或关闭「生成启动初始化表 (vLinkGen)」"
        )

    vlg_outputs, vlg_paths = _discover_module_template_outputs(project, "vLinkGen")
    vlg_ver = _template_minor_version(vlg_paths)
    collisions = [name for name in vlg_outputs if name.lower() in _BUILTIN_VLINKGEN_OUTPUTS]
    if collisions:
        ver_note = ""
        if vlg_ver is not None and vlg_ver != (2, 19):
            ver_note = f"（模板版本 {vlg_ver[0]}.{vlg_ver[1]} 与内置 2.19 不一致）"
        errors.append(
            "启动契约冲突：工程 vLinkGen 模板与内存布局内置 vLinkGen 2.19 初始化表同时生成 "
            f"{', '.join(sorted(collisions))}（共享头文件保护宏 VLINKGEN_CFG_H）{ver_note}。"
            "请关闭「生成启动初始化表 (vLinkGen)」或移除冲突的 templates/vLinkGen 模板"
        )

    return StartupContractReport(
        errors=tuple(errors),
        vbrs_outputs=tuple(sorted(vbrs_outputs)),
        vlinkgen_outputs=tuple(sorted(vlg_outputs)),
        vlinkgen_template_version=vlg_ver,
        is_64bit_mode=is_64bit,
    )


def validate_vlinkgen_startup_contract(project, *, generate_init_tables: bool) -> List[str]:
    """Return startup contract error messages when built-in init tables conflict with project templates."""
    return list(inspect_vlinkgen_startup_contract(project, generate_init_tables=generate_init_tables).errors)
