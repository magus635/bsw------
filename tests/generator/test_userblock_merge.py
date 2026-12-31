"""Unit tests for reusable <USERBLOCK> incremental merge and appl_source manifest routing."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from autosar_configurator.core import project_paths
from autosar_configurator.core.model.configuration_model import EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.core.project_paths import ProjectDirectories
from autosar_configurator.core.workspace_manager import WorkspaceProject
from autosar_configurator.generator import CodeGenerator
from autosar_configurator.generator.userblock_merge import (
    UNRECOGNIZED_USERBLOCKS_PLACEHOLDER,
    UserBlockMergeError,
    merge_userblocks,
    parse_userblocks,
    write_merged_userblock_file,
)


def _ub(name: str, body: str = "") -> str:
    open_line = f"/* <USERBLOCK {name}> */\n"
    close_line = "/* </USERBLOCK> */\n"
    return f"{open_line}{body}{close_line}"


def _sample_c(header: str = "/* v1 */", extra_block: str = "", include_placeholder: bool = True) -> str:
    parts = [
        f"{header}\n",
        _ub("User Includes", ""),
        "void GeneratedFunc(void)\n{\n",
        "  GeneratedInit();\n",
        _ub("GeneratedFunc", "  /* default */\n"),
        "}\n",
    ]
    if extra_block:
        parts.append(extra_block)
    if include_placeholder:
        parts.append(f"{UNRECOGNIZED_USERBLOCKS_PLACEHOLDER}\n")
    return "".join(parts)


def test_parse_and_merge_preserves_user_code_and_updates_generated_sections():
    existing = _sample_c(header="/* old header */").replace(
        "  /* default */\n", "  MyCustomCall();\n"
    ).replace(
        "/* <USERBLOCK User Includes> */\n",
        '/* <USERBLOCK User Includes> */\n#include "Board.h"\n',
    )
    rendered = _sample_c(header="/* new header */", extra_block="void NewFunc(void)\n{\n" + _ub("NewFunc", "  return;\n") + "}\n")
    rendered = rendered.replace("GeneratedInit();", "GeneratedInitV2();")

    merged, preserved, unrecognized = merge_userblocks(rendered, existing, source_label="Test.c")
    assert "/* new header */" in merged
    assert "/* old header */" not in merged
    assert "GeneratedInitV2();" in merged
    assert '#include "Board.h"' in merged
    assert "MyCustomCall();" in merged
    assert "  /* default */" not in merged
    assert "void NewFunc(void)" in merged
    assert "  return;\n" in merged
    assert preserved == ("GeneratedFunc", "User Includes")
    assert unrecognized == ()
    assert UNRECOGNIZED_USERBLOCKS_PLACEHOLDER not in merged


def test_merge_preserves_nonempty_unrecognized_userblock_under_if_zero():
    existing = _sample_c() + _ub("LegacyBlock", "  LegacyCode();\n") + _ub("EmptyOldBlock", "  \n")
    rendered = _sample_c()

    merged, _preserved, unrecognized = merge_userblocks(rendered, existing, source_label="Test.c")
    assert unrecognized == ("LegacyBlock",)
    assert "#if 0 /* Unrecognized USERBLOCKs preserved from previous file */" in merged
    assert "LegacyCode();" in merged
    assert "EmptyOldBlock" not in merged
    assert UNRECOGNIZED_USERBLOCKS_PLACEHOLDER not in merged


def test_write_merged_userblock_file_preserves_crlf_backup_and_idempotency(tmp_path: Path):
    target = tmp_path / "Stub.c"
    rendered = _sample_c(header="/* v1 */")

    res1 = write_merged_userblock_file(target, rendered, default_eol="\r\n")
    assert res1.created is True and res1.written is True and res1.unchanged is False and res1.backup is None
    assert b"\r\n" in target.read_bytes()

    # Immediate re-write is an idempotent no-op.
    res_noop = write_merged_userblock_file(target, rendered)
    assert res_noop.created is False and res_noop.written is False and res_noop.unchanged is True
    assert res_noop.backup is None

    # User edits inside USERBLOCK + template changes outside USERBLOCK.
    user_txt = target.read_text(encoding="utf-8").replace("/* default */", "UserHook();")
    target.write_bytes(user_txt.encode("utf-8").replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))

    res2 = write_merged_userblock_file(target, _sample_c(header="/* v2 */"))
    assert res2.created is False and res2.written is True and res2.unchanged is False
    assert res2.backup is not None and res2.backup.is_file()
    raw = target.read_bytes()
    assert b"\r\n" in raw
    assert (raw.count(b"\n") - raw.count(b"\r\n")) == 0
    txt = raw.decode("utf-8")
    assert "/* v2 */" in txt and "UserHook();" in txt


@pytest.mark.parametrize(
    "broken",
    [
        "/* <USERBLOCK A> */\ncode\n",
        "/* </USERBLOCK> */\n",
        "/* <USERBLOCK A> */\n/* <USERBLOCK B> */\n/* </USERBLOCK> */\n/* </USERBLOCK> */\n",
        "/* <USERBLOCK A> */\n/* </USERBLOCK> */\n/* <USERBLOCK A> */\n/* </USERBLOCK> */\n",
        "/* <USERBLOCK A> </USERBLOCK> */\n",
        "// <USERBLOCK A>\n// </USERBLOCK>\n",
        "<USERBLOCK A>\n/* </USERBLOCK> */\n",
    ],
)
def test_parse_userblocks_rejects_malformed_markers(broken: str):
    with pytest.raises(UserBlockMergeError):
        parse_userblocks(broken, source_label="Broken.c")


def _make_manifest_generator(tmp_path: Path, appl_source_dir: Path | None, entry_overrides: dict | None = None):
    tpl_dir = tmp_path / "templates" / "Demo"
    (tpl_dir / "include").mkdir(parents=True)
    (tpl_dir / "src").mkdir(parents=True)
    (tpl_dir / "include" / "Demo_Cfg.h").write_text("#define DEMO_CFG 1\n", encoding="utf-8")
    (tpl_dir / "src" / "Demo_Callout_Stubs.c").write_text(
        _sample_c(header="/* gen v[!\"1\"!] */"), encoding="utf-8"
    )
    entry = {
        "template": "src/Demo_Callout_Stubs.c",
        "output": "Demo_Callout_Stubs.c",
        "target": "appl_source",
        "rel_dir": ".",
        "merge": "userblock",
    }
    if entry_overrides:
        entry.update(entry_overrides)
    (tpl_dir / "outputs.json").write_text(json.dumps({"outputs": [entry]}), encoding="utf-8")
    return CodeGenerator(
        EcucModuleDef(short_name="Demo", definition_ref="/Test/Demo"),
        EcucModuleConfiguration(short_name="Demo", definition_ref="/Test/Demo"),
        project_template_dir=tmp_path / "templates",
        appl_source_dir=appl_source_dir,
    )


def test_codegen_routes_appl_source_merges_and_isolates_gen(tmp_path: Path):
    gen_root = tmp_path / "gen"
    appl_root = tmp_path / "Appl" / "Source"
    gen = _make_manifest_generator(tmp_path, appl_root)

    assert gen.generate_all(gen_root), gen.last_error
    stub = appl_root / "Demo_Callout_Stubs.c"
    assert stub.is_file()
    assert (gen_root / "Demo" / "include" / "Demo_Cfg.h").is_file()
    assert not (gen_root / "Demo" / "Demo_Callout_Stubs.c").exists()
    assert len(gen.last_merge_results) == 1 and gen.last_merge_results[0].created is True

    # Edit user code and template outside USERBLOCK, then re-generate.
    stub.write_text(stub.read_text(encoding="utf-8").replace("/* default */", "KeepMe();"), encoding="utf-8")
    (tmp_path / "templates" / "Demo" / "src" / "Demo_Callout_Stubs.c").write_text(
        _sample_c(header="/* gen v2 */").replace("GeneratedInit();", "GeneratedInitV2();"),
        encoding="utf-8",
    )
    assert gen.generate_all(gen_root), gen.last_error
    updated = stub.read_text(encoding="utf-8")
    assert "/* gen v2 */" in updated and "GeneratedInitV2();" in updated and "KeepMe();" in updated
    assert gen.last_merge_results[-1].backup is not None

    # Idempotent third run.
    assert gen.generate_all(gen_root), gen.last_error
    assert gen.last_merge_results[-1].unchanged is True


def test_codegen_aborts_whole_module_on_broken_userblock(tmp_path: Path):
    gen_root = tmp_path / "gen"
    appl_root = tmp_path / "Appl" / "Source"
    appl_root.mkdir(parents=True)
    stub = appl_root / "Demo_Callout_Stubs.c"
    broken = "/* <USERBLOCK User Includes> */\n// missing close\n"
    stub.write_text(broken, encoding="utf-8")

    gen = _make_manifest_generator(tmp_path, appl_root)
    assert not gen.generate_all(gen_root)
    assert "USERBLOCK" in (gen.last_error or "")
    assert stub.read_text(encoding="utf-8") == broken
    assert not (gen_root / "Demo" / "include" / "Demo_Cfg.h").exists()


def test_codegen_appl_source_falls_back_to_out_module_dir_when_none(tmp_path: Path):
    gen_root = tmp_path / "audit_out"
    gen = _make_manifest_generator(tmp_path, appl_source_dir=None)
    assert gen.generate_all(gen_root), gen.last_error
    assert (gen_root / "Demo" / "Demo_Callout_Stubs.c").is_file()
    assert (gen_root / "Demo" / "include" / "Demo_Cfg.h").is_file()


def test_project_paths_appl_source_resolution_and_dict_compat(tmp_path: Path):
    d_default = ProjectDirectories.default_v8()
    assert "appl_source" not in d_default.to_dict()

    d_explicit = ProjectDirectories.from_dict(
        {"appl_source": r"IntegrationProject\Appl\Source"}, d_default
    )
    assert d_explicit.appl_source == "IntegrationProject/Appl/Source"
    assert d_explicit.to_dict()["appl_source"] == "IntegrationProject/Appl/Source"

    # Explicit appl_source wins.
    p = WorkspaceProject("P", tmp_path / "P.dpa")
    p.directories = d_explicit
    assert project_paths.appl_source_dir(p) == tmp_path / "IntegrationProject/Appl/Source"

    # Fallback order when unset.
    p2 = WorkspaceProject("P2", tmp_path / "P2.dpa")
    p2.directories = d_default
    assert project_paths.appl_source_dir(p2) == tmp_path / "integration"
    (tmp_path / "Appl" / "Source").mkdir(parents=True)
    assert project_paths.appl_source_dir(p2) == tmp_path / "Appl" / "Source"
    (tmp_path / "IntegrationProject" / "Appl" / "Source").mkdir(parents=True)
    assert project_paths.appl_source_dir(p2) == tmp_path / "IntegrationProject" / "Appl" / "Source"


def _ub_no_trailing(name: str, body: str = "") -> str:
    return (
        "/**********************************************************************************************************************\n"
        f" * DO NOT CHANGE THIS COMMENT!           <USERBLOCK {name}>\n"
        " *********************************************************************************************************************/\n"
        f"{body}"
        "/**********************************************************************************************************************\n"
        " * DO NOT CHANGE THIS COMMENT!           </USERBLOCK>\n"
        " *********************************************************************************************************************/\n"
    )


def test_codegen_single_module_multiple_appl_source_userblock_files(tmp_path: Path):
    gen_root = tmp_path / "gen"
    appl_root = tmp_path / "Appl" / "Source"
    tpl_dir = tmp_path / "templates" / "Os"
    (tpl_dir / "include").mkdir(parents=True)
    (tpl_dir / "src").mkdir(parents=True)
    (tpl_dir / "include" / "Os_Cfg.h").write_text("#define OS_CFG 1\n", encoding="utf-8")
    (tpl_dir / "src" / "Os_Callout_Stubs.c").write_text(
        _ub_no_trailing("OS_Callout_Stubs_Include", '#include "EcuM.h"\n')
        + _ub_no_trailing("OS_Callout_Stubs_ErrorHook", "  DefaultErr();\n")
        + f"{UNRECOGNIZED_USERBLOCKS_PLACEHOLDER}\n",
        encoding="utf-8",
    )
    (tpl_dir / "src" / "BswInit.c").write_text(
        _ub_no_trailing("User Includes", "")
        + _ub_no_trailing("TaskA begin block", "")
        + "  /* Empty Stub for \"TaskA\" */\n"
        + _ub_no_trailing("TaskA end block", "")
        + f"{UNRECOGNIZED_USERBLOCKS_PLACEHOLDER}\n",
        encoding="utf-8",
    )
    manifest = {
        "outputs": [
            {
                "template": "src/Os_Callout_Stubs.c",
                "output": "Os_Callout_Stubs.c",
                "target": "appl_source",
                "rel_dir": ".",
                "merge": "userblock",
            },
            {
                "template": "src/BswInit.c",
                "output": "BswInit.c",
                "target": "appl_source",
                "rel_dir": ".",
                "merge": "userblock",
            },
        ]
    }
    (tpl_dir / "outputs.json").write_text(json.dumps(manifest), encoding="utf-8")

    gen = CodeGenerator(
        EcucModuleDef(short_name="Os", definition_ref="/Test/Os"),
        EcucModuleConfiguration(short_name="Os", definition_ref="/Test/Os"),
        project_template_dir=tmp_path / "templates",
        appl_source_dir=appl_root,
    )

    # First run: create both appl_source files and isolate gen/Os.
    assert gen.generate_all(gen_root), gen.last_error
    os_stub = appl_root / "Os_Callout_Stubs.c"
    bsw_init = appl_root / "BswInit.c"
    assert os_stub.is_file() and bsw_init.is_file()
    assert (gen_root / "Os" / "include" / "Os_Cfg.h").is_file()
    assert not (gen_root / "Os" / "Os_Callout_Stubs.c").exists()
    assert not (gen_root / "Os" / "BswInit.c").exists()
    assert len(gen.last_merge_results) == 2
    assert all(r.created and r.written and not r.unchanged for r in gen.last_merge_results)

    # Second run: customize user blocks and update template -> both merge cleanly.
    os_stub.write_text(
        os_stub.read_text(encoding="utf-8").replace("DefaultErr();", "CustomErr();"),
        encoding="utf-8",
    )
    bsw_init.write_text(
        bsw_init.read_text(encoding="utf-8").replace(
            "<USERBLOCK TaskA begin block>\n"
            " *********************************************************************************************************************/\n",
            "<USERBLOCK TaskA begin block>\n"
            " *********************************************************************************************************************/\n"
            "  TaskAUserInit();\n",
        ),
        encoding="utf-8",
    )
    (tpl_dir / "src" / "Os_Callout_Stubs.c").write_text(
        "/* updated os stub */\n"
        + _ub_no_trailing("OS_Callout_Stubs_Include", '#include "EcuM.h"\n')
        + _ub_no_trailing("OS_Callout_Stubs_ErrorHook", "  DefaultErr();\n")
        + f"{UNRECOGNIZED_USERBLOCKS_PLACEHOLDER}\n",
        encoding="utf-8",
    )
    assert gen.generate_all(gen_root), gen.last_error
    assert "/* updated os stub */" in os_stub.read_text(encoding="utf-8")
    assert "CustomErr();" in os_stub.read_text(encoding="utf-8")
    assert "TaskAUserInit();" in bsw_init.read_text(encoding="utf-8")
    assert any(r.path == os_stub and r.backup is not None for r in gen.last_merge_results)

    # Third run: strictly idempotent no-op for both files.
    assert gen.generate_all(gen_root), gen.last_error
    assert len(gen.last_merge_results) == 2
    assert all(r.unchanged and not r.written and r.backup is None for r in gen.last_merge_results)


def test_os_bswinit_banner_style_eol_and_unrecognized_task_preservation(tmp_path: Path):
    # Existing BswInit.c uses LF and has a non-empty user block for a removed task.
    bsw_existing = (
        _ub_no_trailing("User Includes", '#include "Custom.h"\n')
        + _ub_no_trailing("OldTask begin block", "  LegacyTaskWork();\n")
        + _ub_no_trailing("OldTask end block", "")
        + _ub_no_trailing("RemovedEmpty begin block", "  \n")
    )
    bsw_rendered = (
        _ub_no_trailing("User Includes", "")
        + _ub_no_trailing("BswInit_NvMReadAll begin block", "")
        + _ub_no_trailing("BswInit_NvMReadAll end block", "")
        + f"{UNRECOGNIZED_USERBLOCKS_PLACEHOLDER}\n"
    )
    bsw_path = tmp_path / "BswInit.c"
    bsw_path.write_bytes(bsw_existing.encode("utf-8"))
    res_bsw = write_merged_userblock_file(bsw_path, bsw_rendered)
    assert res_bsw.written and not res_bsw.unchanged
    assert res_bsw.unrecognized_userblocks == ("OldTask begin block",)
    bsw_raw = bsw_path.read_bytes()
    assert b"\r\n" not in bsw_raw
    bsw_txt = bsw_raw.decode("utf-8")
    assert '#include "Custom.h"' in bsw_txt
    assert "#if 0 /* Unrecognized USERBLOCKs preserved from previous file */" in bsw_txt
    assert "LegacyTaskWork();" in bsw_txt
    assert "RemovedEmpty" not in bsw_txt
    assert UNRECOGNIZED_USERBLOCKS_PLACEHOLDER not in bsw_txt

    # Existing Os_Callout_Stubs.c uses CRLF and keeps CRLF after merge.
    os_existing = (
        _ub_no_trailing("OS_Callout_Stubs_Include", '#include "EcuM.h"\n')
        + _ub_no_trailing("OS_Callout_Stubs_ShutdownHook", "  CustomShutdown();\n")
    ).replace("\n", "\r\n")
    os_rendered = (
        "/* header */\n"
        + _ub_no_trailing("OS_Callout_Stubs_Include", '#include "EcuM.h"\n')
        + _ub_no_trailing("OS_Callout_Stubs_ShutdownHook", "  EcuM_Shutdown();\n")
        + f"{UNRECOGNIZED_USERBLOCKS_PLACEHOLDER}\n"
    )
    os_path = tmp_path / "Os_Callout_Stubs.c"
    os_path.write_bytes(os_existing.encode("utf-8"))
    res_os = write_merged_userblock_file(os_path, os_rendered)
    assert res_os.written and res_os.unrecognized_userblocks == ()
    os_raw = os_path.read_bytes()
    assert b"\r\n" in os_raw and (os_raw.count(b"\n") - os_raw.count(b"\r\n")) == 0
    os_txt = os_raw.decode("utf-8")
    assert "/* header */" in os_txt and "CustomShutdown();" in os_txt
