"""THA6206 storage stack fixtures. Only copies of ECUC objects are modified."""
from copy import deepcopy
from functools import lru_cache
from pathlib import Path
import re

import pytest

from autosar_configurator.core import project_paths
from autosar_configurator.core.model.configuration_model import EcucContainerValue, EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.core.workspace_manager import WorkspaceManager
from autosar_configurator.generator import CodeGenerator

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / "project5/StartApplication/StartApplication.dpa"
REFERENCE = ROOT / "StartApplication_org2/StartApplication/Appl/GenData"
SERVICES = ("Read", "Write", "EraseImmediateBlock", "InvalidateBlock",
            "Cancel", "GetStatus", "GetJobResult", "SetMode")


@lru_cache(maxsize=1)
def _read_workspace():
    # Pytest registers an imported fixture separately for each test module.
    # Parse the full workspace once and copy configurations before mutation.
    if not PROJECT.is_file():
        pytest.skip("External THA6206 workspace not installed")
    project, failures = WorkspaceManager().load_project(PROJECT)
    assert not failures, failures
    return project


@pytest.fixture(scope="session")
def workspace():
    return _read_workspace()


@pytest.fixture
def model(workspace):
    configs = {n: (m.module_def, m.configuration)
               for n, m in workspace.module_managers.items()
               if m.module_def and m.configuration}
    for name in ("NvM", "MemIf", "Fee"):
        definition, configuration = configs[name]
        configs[name] = (definition, deepcopy(configuration))
    return configs


def generator(project, configs, module="NvM", overlay=None):
    base, package = project_paths.template_sources(project, module)
    return CodeGenerator(
        *configs[module], project_template_dir=overlay or base, package_template_dir=package,
        project_root=project_paths.project_root(project), all_configurations=configs,
        variant_name=project.active_variant, project_variants=project.variants,
        variant_overrides=configs[module][1].variant_overrides.get(project.active_variant, {}),
        package_dir_name=project_paths.package_dir_name(project, module),
        ecu_resources=project.ecu_resources, selected_chip=project.selected_chip,
    )


def generate(project, configs, dest, module="NvM"):
    gen = generator(project, configs, module)
    assert gen.generate_all(dest, variant=project.active_variant), gen.last_error
    assert not gen.warnings
    return dest / module


def lines(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    assert "[!" not in text
    clean = re.sub(r"/\*.*?\*/|//[^\n]*", "", text, flags=re.S)
    return [re.findall(r'"(?:\\.|[^"\\])*"|\w+|&&|\|\||<<|>>|==|!=|->|##|\S', line)
            for line in clean.splitlines() if line.strip()]


def container(configs, name, module="NvM"):
    return next(x for x in configs[module][1].containers if x.short_name == name)


def set_values(node, **values):
    for key, value in values.items():
        node.set_parameter_value(key, value, f"{node.definition_ref}/{key}")


def custom_api(device, name="Adapter"):
    api = EcucContainerValue(name, f"{device.definition_ref}/MemIfMemHwAAPI")
    set_values(api, MemIfMemHwAIncludeFile="BoardApi.h",
               **{f"MemIfMemHwA{s}": f"Board_{s}" for s in SERVICES})
    device.add_sub_container(api)
    return api


def add_ea(configs, *, mapped=True, index=0):
    """Place Ea before Fee by default. Extra test drivers have distinct API infixes."""
    name = f"Ea{index}" if index else "Ea"
    path = f"/MICROSAR/Ea_31_Adapter{index}/Ea" if index else "/MICROSAR/Ea"
    general = f"Main{index}" if index else "EaGeneral"
    ea = EcucModuleConfiguration(short_name=name, definition_ref=path)
    ea.add_container(EcucContainerValue(general, f"{path}/EaGeneral"))
    configs[name] = (EcucModuleDef(name, definition_ref=path), ea)
    if not mapped:
        return None
    memif = configs["MemIf"][1]
    if index == 0:
        set_values(container(configs, "MemIfMemHwA", "MemIf"), MemIfMemHwAId=1)
    device = EcucContainerValue(f"Device{index}", f"{memif.definition_ref}/MemIfMemHwA")
    set_values(device, MemIfMemHwAId=index)
    device.set_reference_value("MemIfMemHwARef", f"/ActiveEcuC/{name}/{general}",
                               f"{device.definition_ref}/MemIfMemHwARef",
                               dest_type="ECUC-REFERENCE-DEF", value_ref_dest="ECUC-CONTAINER-VALUE")
    memif.add_container(device)
    return device
