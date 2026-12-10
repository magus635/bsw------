"""Regression tests for removed module-specific precomputed template data vars."""

from pathlib import Path

import pytest

from autosar_configurator.core.model.configuration_model import EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.generator.generator import CodeGenerator


def _make_generator(
    module_name: str, template_root: Path
) -> CodeGenerator:
    mod_def = EcucModuleDef(
        short_name=module_name,
        definition_ref=f"/MICROSAR/{module_name}",
    )
    cfg = EcucModuleConfiguration(
        short_name=module_name,
        definition_ref=f"/MICROSAR/{module_name}",
    )
    return CodeGenerator(
        mod_def,
        cfg,
        project_template_dir=template_root,
        ecu_resources={},
    )


@pytest.mark.parametrize(
    ("module_name", "var_name", "file_name"),
    [
        ("PduR", "PduRData", "PduR_Cfg.h"),
        ("ComM", "ComMData", "ComM_Cfg.h"),
        ("CanIf", "CanIfData", "CanIf_Cfg.h"),
    ],
)
@pytest.mark.parametrize(
    "directive",
    [
        '[!"${var}/value"!]',
        '[!LOOP "${var}/items"!][!ENDLOOP!]',
    ],
)
def test_removed_precomputed_var_fails_fast_without_writing_files(
    tmp_path: Path,
    module_name: str,
    var_name: str,
    file_name: str,
    directive: str,
) -> None:
    tpl_root = tmp_path / "templates"
    tpl_file = tpl_root / module_name / "include" / file_name
    tpl_file.parent.mkdir(parents=True, exist_ok=True)
    tpl_file.write_text(
        f"#define TEST_OUT {directive.format(var=var_name)}\n",
        encoding="utf-8",
    )

    out_dir = tmp_path / "out"
    gen = _make_generator(module_name, tpl_root)
    ok = gen.generate_all(out_dir, force=True)

    assert ok is False
    assert gen.last_status == "failed"
    assert gen.last_error is not None
    assert "No module named" not in gen.last_error
    assert f"${var_name}" in gen.last_error
    assert "removed precomputed variable" in gen.last_error
    assert not out_dir.exists() or not any(out_dir.rglob("*"))


@pytest.mark.parametrize(
    ("module_name", "var_name", "file_name"),
    [
        ("PduR", "PduRData", "PduR_Cfg.h"),
        ("ComM", "ComMData", "ComM_Cfg.h"),
        ("CanIf", "CanIfData", "CanIf_Cfg.h"),
    ],
)
def test_comments_mentioning_removed_var_do_not_trigger_error(
    tmp_path: Path,
    module_name: str,
    var_name: str,
    file_name: str,
) -> None:
    tpl_root = tmp_path / "templates"
    tpl_file = tpl_root / module_name / "include" / file_name
    tpl_file.parent.mkdir(parents=True, exist_ok=True)
    tpl_file.write_text(
        f"/* Legacy ${var_name} removed */\n"
        f"[!/* ${var_name} comment */!]\n"
        f'#define MOD_NAME "[!"as:modconf(\'{module_name}\')[1]/@name"!]"\n',
        encoding="utf-8",
    )

    out_dir = tmp_path / "out"
    gen = _make_generator(module_name, tpl_root)
    ok = gen.generate_all(out_dir, force=True)

    assert ok is True
    generated = out_dir / module_name / "include" / file_name
    assert generated.is_file()
    assert f'#define MOD_NAME "{module_name}"' in generated.read_text(encoding="utf-8")


def test_local_var_definition_with_removed_name_is_allowed(tmp_path: Path) -> None:
    tpl_root = tmp_path / "templates"
    tpl_file = tpl_root / "PduR" / "include" / "PduR_Cfg.h"
    tpl_file.parent.mkdir(parents=True, exist_ok=True)
    tpl_file.write_text(
        '[!VAR "PduRData" = "\'LOCAL_OK\'"!]\n'
        '#define TEST_VAL [!"$PduRData"!]\n',
        encoding="utf-8",
    )

    out_dir = tmp_path / "out"
    gen = _make_generator("PduR", tpl_root)
    ok = gen.generate_all(out_dir, force=True)

    assert ok is True
    generated = out_dir / "PduR" / "include" / "PduR_Cfg.h"
    assert "#define TEST_VAL LOCAL_OK" in generated.read_text(encoding="utf-8")


def test_macro_param_with_removed_name_is_allowed(tmp_path: Path) -> None:
    tpl_root = tmp_path / "templates"
    tpl_file = tpl_root / "PduR" / "include" / "PduR_Cfg.h"
    tpl_file.parent.mkdir(parents=True, exist_ok=True)
    tpl_file.write_text(
        '[!MACRO "Emit", "PduRData"!][!"$PduRData"!][!ENDMACRO!]\n'
        '[!CALL "Emit", "PduRData"="\'MACRO_OK\'"!]\n',
        encoding="utf-8",
    )

    out_dir = tmp_path / "out"
    gen = _make_generator("PduR", tpl_root)
    ok = gen.generate_all(out_dir, force=True)

    assert ok is True
    generated = out_dir / "PduR" / "include" / "PduR_Cfg.h"
    assert "MACRO_OK" in generated.read_text(encoding="utf-8")
