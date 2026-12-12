"""Regression tests for the ComStack_Cfg.h template migration.

Drives the rule-recovered EcuC template pack (``template_packs/EcuC``) through the
existing ``CodeGenerator``/``render_comstack_cfg_h`` path and verifies it preserves
the DaVinci behavior recovered from ``EcuC_AsrEcuC``:

* file is emitted even when ``EcucPduCollection`` is absent, but without typedefs;
* supported ``PduIdTypeEnum``/``PduLengthTypeEnum`` enum values map to ``uint8`` /
  ``uint16`` / ``uint32``;
* unsupported enum values fail via ``[!ERROR!]`` instead of falling back;
* no ``Std_Types.h`` include is added (matches the reference consumption convention);
* object-link comments reference ``EcucPduCollection[0:...]``.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from autosar_configurator.core.model.configuration_model import (
    EcucContainerValue,
    EcucModuleConfiguration,
)
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucModuleDef,
    EcucParameterDef,
    EcucParameterType,
)
from autosar_configurator.generator.generator import CodeGenerator
from autosar_configurator.generator.platform_gen import render_comstack_cfg_h


def _build_ecuc(tmp_path: Path) -> tuple:
    """Project with an EcuC definition containing an optional ``EcucPduCollection``."""
    proj_dir = tmp_path / "proj"
    proj_dir.mkdir(parents=True)
    ws = __import__("autosar_configurator.core.workspace_manager", fromlist=["WorkspaceManager"]).WorkspaceManager()
    project = ws.create_project("Cs", proj_dir / "Cs.dpa", format_version=8)

    mod_def = EcucModuleDef("EcuC", definition_ref="/MICROSAR/EcuC")
    coll_def = EcucContainerDef("EcucPduCollection", "/MICROSAR/EcuC/EcucPduCollection")
    coll_def.lower_multiplicity = 0
    coll_def.upper_multiplicity = 1
    coll_def.add_parameter(EcucParameterDef("PduIdTypeEnum", EcucParameterType.ENUMERATION, literals=["UINT8", "UINT16"], default_value="UINT8"))
    coll_def.add_parameter(EcucParameterDef("PduLengthTypeEnum", EcucParameterType.ENUMERATION, literals=["UINT8", "UINT16", "UINT32"], default_value="UINT8"))
    coll_def.config_class = None
    mod_def.add_container(coll_def)
    mgr = project.add_module(mod_def, proj_dir / "config" / "EcuC.arxml")

    def set_values(pdu_id, pdu_len):
        cfg = mgr.configuration
        coll = EcucContainerValue("EcucPduCollection", "/MICROSAR/EcuC/EcucPduCollection", "ECUC-PARAM-CONF-CONTAINER-DEF")
        if pdu_id is not None:
            coll.set_parameter_value("PduIdTypeEnum", pdu_id, "/MICROSAR/EcuC/EcucPduCollection/PduIdTypeEnum")
        if pdu_len is not None:
            coll.set_parameter_value("PduLengthTypeEnum", pdu_len, "/MICROSAR/EcuC/EcucPduCollection/PduLengthTypeEnum")
        cfg.add_container(coll)

    return project, mod_def, set_values


def _bind_template_pack(tmp_path: Path, project) -> Path:
    tpl_src = Path(__file__).resolve().parents[2] / "template_packs" / "EcuC"
    from autosar_configurator.core import project_paths
    tpl_dst = project_paths.project_root(project) / "templates" / "EcuC"
    tpl_dst.mkdir(parents=True, exist_ok=True)
    shutil.copytree(tpl_src, tpl_dst, dirs_exist_ok=True)
    return project_paths.project_root(project) / "templates" / "EcuC"


def _render(project, set_values=None, pdu_id=None, pdu_len=None):
    from autosar_configurator.core import project_paths
    mgr = project.module_managers["EcuC"]
    if set_values is not None:
        set_values()
    root = project_paths.project_root(project)
    gen = CodeGenerator(
        mgr.module_def,
        mgr.configuration,
        project_template_dir=root / "templates",
        package_template_dir=None,
        all_configurations={k: (m.module_def, m.configuration) for k, m in project.module_managers.items() if m.configuration is not None},
        ecu_resources=getattr(project, "ecu_resources", None),
        selected_chip=getattr(project, "selected_chip", None),
        project_root=root,
        package_dir_name="EcuC",
    )
    out = tmp_path_out()
    ok = gen.generate_all(out, flat=True)
    return ok, gen, out


def tmp_path_out():
    import tempfile
    return Path(tempfile.mkdtemp())


@pytest.mark.parametrize("pdu_id,pdu_len,expected_id,expected_len", [
    ("UINT8", "UINT8", "uint8", "uint8"),
    ("UINT8", "UINT16", "uint8", "uint16"),
    ("UINT8", "UINT32", "uint8", "uint32"),
    ("UINT16", "UINT8", "uint16", "uint8"),
    ("UINT16", "UINT16", "uint16", "uint16"),
    ("UINT16", "UINT32", "uint16", "uint32"),
])
def test_existing_collection_emits_expected_types(tmp_path, pdu_id, pdu_len, expected_id, expected_len):
    project, mod_def, set_values = _build_ecuc(tmp_path)
    _bind_template_pack(tmp_path, project)
    ok, gen, out = _render(project, set_values=lambda: set_values(pdu_id, pdu_len))
    assert ok is True
    assert gen.last_status == "generated"
    header = (out / "include" / "ComStack_Cfg.h").read_text(encoding="utf-8")
    assert f"typedef {expected_id} PduIdType;" in header
    assert f"typedef {expected_len} PduLengthType;" in header
    assert "/ActiveEcuC/EcuC/EcucPduCollection[0:PduIdTypeEnum]" in header
    assert "/ActiveEcuC/EcuC/EcucPduCollection[0:PduLengthTypeEnum]" in header
    assert '#include "Std_Types.h"' not in header
    assert "/**********************************************************************************************************************\n *  FILE DESCRIPTION" in header
    assert header.rstrip().endswith("*/") or "#endif  /* COMSTACK_CFG_H */" in header


def test_absent_collection_emits_shell_header(tmp_path):
    project, mod_def, set_values = _build_ecuc(tmp_path)
    _bind_template_pack(tmp_path, project)
    ok, gen, out = _render(project)  # no EcucPduCollection instance
    assert ok is True
    assert gen.last_status == "generated"
    header = (out / "include" / "ComStack_Cfg.h").read_text(encoding="utf-8")
    assert "PduIdType" not in header
    assert "PduLengthType" not in header
    assert "#if !defined (COMSTACK_CFG_H)" in header
    assert "#endif  /* COMSTACK_CFG_H */" in header
    assert '#include "Std_Types.h"' not in header


def test_unsupported_enum_fails_and_writes_nothing(tmp_path):
    project, mod_def, set_values = _build_ecuc(tmp_path)
    _bind_template_pack(tmp_path, project)
    ok, gen, out = _render(project, set_values=lambda: set_values("UINT64", "UINT8"))
    assert ok is False
    assert gen.last_status == "failed"
    assert gen.last_error is not None
    assert "PduIdTypeEnum" in gen.last_error
    # Template failure is atomic: no output files for the batch.
    assert not out.exists() or not any(out.rglob("*"))


def test_render_comstack_cfg_h_without_collection_emits_shell(tmp_path):
    project, mod_def, set_values = _build_ecuc(tmp_path)
    _bind_template_pack(tmp_path, project)
    cs = render_comstack_cfg_h(project)
    assert cs is not None
    assert "PduIdType" not in cs
    assert "#if !defined (COMSTACK_CFG_H)" in cs
    assert "#endif  /* COMSTACK_CFG_H */" in cs


def test_render_comstack_cfg_h_no_template_returns_none(tmp_path):
    project, mod_def, set_values = _build_ecuc(tmp_path)
    # Intentionally do not bind any EcuC template source.
    cs = render_comstack_cfg_h(project)
    assert cs is None


def test_consumption_chain_compiles(tmp_path):
    """``ComStack_Cfg.h`` plus a consumer header and minimal ``Std_Types.h`` compile.

    The reference consumption convention supplies the primitive types through the
    consumer's ``Std_Types.h`` include first; ``ComStack_Cfg.h`` itself does not
    include ``Std_Types.h`` (matching the DaVinci reference output).
    """
    import subprocess

    project, mod_def, set_values = _build_ecuc(tmp_path)
    _bind_template_pack(tmp_path, project)
    ok, gen, out = _render(project, set_values=lambda: set_values("UINT16", "UINT8"))
    assert ok is True

    (tmp_path / "Std_Types.h").write_text(
        '\n'.join([
            "#ifndef STD_TYPES_H",
            "#define STD_TYPES_H",
            "typedef unsigned char uint8;",
            "typedef unsigned short uint16;",
            "typedef unsigned long uint32;",
            "#endif",
        ]),
        encoding="utf-8",
    )
    consumer = tmp_path / "consumer.c"
    consumer.write_text(
        '\n'.join([
            '#include "Std_Types.h"',
            '#include "ComStack_Cfg.h"',
            'static PduIdType g_pdu_id = 0U;',
            'static PduLengthType g_pdu_len = 0U;',
            'int main(void){ return (int)g_pdu_id + (int)g_pdu_len; }',
        ]),
        encoding="utf-8",
    )
    cc = shutil.which("clang") or shutil.which("cc") or shutil.which("gcc")
    if cc is None:
        pytest.skip("No host C compiler available for consumption-chain check")
    subprocess.run([cc, "-fsyntax-only", "-I", str(out / "include"), "-I", str(tmp_path), str(consumer)],
                   check=True, capture_output=True)
