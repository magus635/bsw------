"""Tests for multi-instance same-definition modules (e.g. Wdg + Wdg_001).

Covers:
1. as:modconf('Wdg') resolves strictly by module definition name, never instance name.
2. Self-binding priority: as:modconf('Wdg')[1] resolves to the currently rendering module.
3. Predicate selection: as:modconf('Wdg')[name(.)='Wdg_001'] and [name(.)='Wdg'],
   including chained predicates and trailing navigation paths.
4. Both load orders produce identical results.
5. CodeGenerator discovers definition-prefixed templates (Wdg_Cfg.h, Wdg_PBcfg.c) for
   instance Wdg_001, preserves their real output names, and writes both Wdg and Wdg_001
   into <out>/Wdg/ without clobbering each other.
"""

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
from autosar_configurator.generator.eb_template_engine import EBTemplateEngine
from autosar_configurator.generator.generator import CodeGenerator


def _make_wdg_pair():
    """Build two distinct Wdg module definitions & instances sharing short_name='Wdg'."""
    sbc_def = EcucModuleDef(
        short_name="Wdg",
        definition_ref="/MICROSAR/Wdg_30_Sbc/Wdg",
        ar_path="/MICROSAR/Wdg_30_Sbc/Wdg",
    )
    sbc_gen = EcucContainerDef(
        short_name="WdgGeneral",
        definition_ref="/MICROSAR/Wdg_30_Sbc/Wdg/WdgGeneral",
        lower_multiplicity=1,
        upper_multiplicity=1,
    )
    sbc_gen.add_parameter(
        EcucParameterDef(
            short_name="WdgTag",
            param_type=EcucParameterType.STRING,
            definition_ref="/MICROSAR/Wdg_30_Sbc/Wdg/WdgGeneral/WdgTag",
            default_value="SBC_DEFAULT",
        )
    )
    sbc_def.add_container(sbc_gen)

    sbc_cfg = EcucModuleConfiguration(
        short_name="Wdg",
        definition_ref="/MICROSAR/Wdg_30_Sbc/Wdg",
    )
    sbc_gen_val = EcucContainerValue(
        short_name="WdgGeneral_Core0",
        definition_ref="/MICROSAR/Wdg_30_Sbc/Wdg/WdgGeneral",
    )
    sbc_gen_val.set_parameter_value(
        "WdgTag", "FROM_SBC", "/MICROSAR/Wdg_30_Sbc/Wdg/WdgGeneral/WdgTag"
    )
    sbc_cfg.add_container(sbc_gen_val)

    mcal_def = EcucModuleDef(
        short_name="Wdg",
        definition_ref="/THA6_AS440_FuSa/Wdg",
        ar_path="/THA6_AS440_FuSa/Wdg",
    )
    mcal_gen = EcucContainerDef(
        short_name="WdgGeneral",
        definition_ref="/THA6_AS440_FuSa/Wdg/WdgGeneral",
        lower_multiplicity=1,
        upper_multiplicity=1,
    )
    mcal_gen.add_parameter(
        EcucParameterDef(
            short_name="WdgTag",
            param_type=EcucParameterType.STRING,
            definition_ref="/THA6_AS440_FuSa/Wdg/WdgGeneral/WdgTag",
            default_value="MCAL_DEFAULT",
        )
    )
    mcal_def.add_container(mcal_gen)

    mcal_cfg = EcucModuleConfiguration(
        short_name="Wdg_001",
        definition_ref="/THA6_AS440_FuSa/Wdg",
    )
    mcal_gen_val = EcucContainerValue(
        short_name="WdgGeneral_Core1",
        definition_ref="/THA6_AS440_FuSa/Wdg/WdgGeneral",
    )
    mcal_gen_val.set_parameter_value(
        "WdgTag", "FROM_MCAL_001", "/THA6_AS440_FuSa/Wdg/WdgGeneral/WdgTag"
    )
    mcal_cfg.add_container(mcal_gen_val)

    return (sbc_def, sbc_cfg), (mcal_def, mcal_cfg)


@pytest.mark.parametrize("mcal_first", [False, True], ids=["sbc-first", "mcal-first"])
def test_modconf_strict_def_self_binding_and_name_predicate(mcal_first: bool):
    (sbc_def, sbc_cfg), (mcal_def, mcal_cfg) = _make_wdg_pair()
    if mcal_first:
        all_modules = {
            "Wdg_001": (mcal_def, mcal_cfg),
            "Wdg": (sbc_def, sbc_cfg),
        }
    else:
        all_modules = {
            "Wdg": (sbc_def, sbc_cfg),
            "Wdg_001": (mcal_def, mcal_cfg),
        }

    engine = EBTemplateEngine(strict=False)
    tpl = (
        "SELF=[!node:value(as:modconf('Wdg')[1]/WdgGeneral/WdgTag)!]\n"
        "OTHER=[!node:value(as:modconf('Wdg')[2]/WdgGeneral/WdgTag)!]\n"
        "BY_NAME_001=[!node:value(as:modconf('Wdg')[name(.)='Wdg_001']/WdgGeneral/WdgTag)!]\n"
        "BY_NAME_WDG=[!node:value(as:modconf('Wdg')[name(.)='Wdg']/WdgGeneral/WdgTag)!]\n"
        "BY_INST_DIRECT=[!IF \"node:exists(as:modconf('Wdg_001'))\"!]FOUND[!ELSE!]NONE[!ENDIF!]\n"
        "COUNT=[!num:i(count(as:modconf('Wdg')))!]\n"
        "LOOP=[!LOOP \"as:modconf('Wdg')\"!][!name(.)!]:[!node:value(./WdgGeneral/WdgTag)!];[!ENDLOOP!]\n"
        "SEL001=[!SELECT \"as:modconf('Wdg')[name(.)='Wdg_001']\"!][!node:value(./WdgGeneral/WdgTag)!][!ENDSELECT!]\n"
        "SELSELF=[!SELECT \"as:modconf('Wdg')[1]\"!][!node:value(./WdgGeneral/WdgTag)!][!ENDSELECT!]\n"
    )

    out_mcal = engine.render(
        tpl,
        {
            "module_def": mcal_def,
            "configuration": mcal_cfg,
            "module_name": "Wdg_001",
            "all_modules": all_modules,
        },
    )
    assert "SELF=FROM_MCAL_001" in out_mcal
    assert "OTHER=FROM_SBC" in out_mcal
    assert "BY_NAME_001=FROM_MCAL_001" in out_mcal
    assert "BY_NAME_WDG=FROM_SBC" in out_mcal
    assert "BY_INST_DIRECT=NONE" in out_mcal
    assert "COUNT=2" in out_mcal
    assert "LOOP=Wdg_001:FROM_MCAL_001;Wdg:FROM_SBC;" in out_mcal
    assert "SEL001=FROM_MCAL_001" in out_mcal
    assert "SELSELF=FROM_MCAL_001" in out_mcal

    out_sbc = engine.render(
        tpl,
        {
            "module_def": sbc_def,
            "configuration": sbc_cfg,
            "module_name": "Wdg",
            "all_modules": all_modules,
        },
    )
    assert "SELF=FROM_SBC" in out_sbc
    assert "OTHER=FROM_MCAL_001" in out_sbc
    assert "BY_NAME_001=FROM_MCAL_001" in out_sbc
    assert "BY_NAME_WDG=FROM_SBC" in out_sbc
    assert "BY_INST_DIRECT=NONE" in out_sbc
    assert "COUNT=2" in out_sbc
    assert "LOOP=Wdg:FROM_SBC;Wdg_001:FROM_MCAL_001;" in out_sbc
    assert "SEL001=FROM_MCAL_001" in out_sbc
    assert "SELSELF=FROM_SBC" in out_sbc


def test_codegen_coexists_in_def_name_output_dir(tmp_path: Path):
    (sbc_def, sbc_cfg), (mcal_def, mcal_cfg) = _make_wdg_pair()
    all_modules = {
        "Wdg": (sbc_def, sbc_cfg),
        "Wdg_001": (mcal_def, mcal_cfg),
    }

    tmpl_root = tmp_path / "templates"
    (tmpl_root / "Wdg_30_Sbc" / "include").mkdir(parents=True)
    (tmpl_root / "Wdg_30_Sbc" / "include" / "Wdg_30_Sbc_Cfg.h").write_text(
        "#define SBC_TAG \"[!node:value(as:modconf('Wdg')[1]/WdgGeneral/WdgTag)!]\"\n"
        "#define OTHER_MCAL \"[!node:value(as:modconf('Wdg')[name(.)='Wdg_001']/WdgGeneral/WdgTag)!]\"\n",
        encoding="utf-8",
    )

    (tmpl_root / "Wdg_001" / "include").mkdir(parents=True)
    (tmpl_root / "Wdg_001" / "include" / "Wdg_Cfg.h").write_text(
        "#define MCAL_TAG \"[!node:value(as:modconf('Wdg')[1]/WdgGeneral/WdgTag)!]\"\n"
        "#define OTHER_SBC \"[!node:value(as:modconf('Wdg')[name(.)='Wdg']/WdgGeneral/WdgTag)!]\"\n",
        encoding="utf-8",
    )
    (tmpl_root / "Wdg_001" / "src").mkdir(parents=True)
    (tmpl_root / "Wdg_001" / "src" / "Wdg_PBcfg.c").write_text(
        "/* [!SELECT \"as:modconf('Wdg')[1]\"!][!node:value(./WdgGeneral/WdgTag)!][!ENDSELECT!] */\n",
        encoding="utf-8",
    )

    out_dir = tmp_path / "gen"

    gen_sbc = CodeGenerator(
        sbc_def,
        sbc_cfg,
        project_template_dir=tmpl_root,
        package_dir_name="Wdg_30_Sbc",
        all_configurations=all_modules,
        project_root=tmp_path,
    )
    assert gen_sbc.generate_all(out_dir, flat=False), gen_sbc.last_error

    gen_mcal = CodeGenerator(
        mcal_def,
        mcal_cfg,
        project_template_dir=tmpl_root,
        package_dir_name="Wdg_THA6_AS440",
        all_configurations=all_modules,
        project_root=tmp_path,
    )
    assert gen_mcal.generate_all(out_dir, flat=False), gen_mcal.last_error

    sbc_hdr = out_dir / "Wdg" / "include" / "Wdg_30_Sbc_Cfg.h"
    mcal_hdr = out_dir / "Wdg" / "include" / "Wdg_Cfg.h"
    mcal_src = out_dir / "Wdg" / "src" / "Wdg_PBcfg.c"
    assert sbc_hdr.is_file()
    assert mcal_hdr.is_file()
    assert mcal_src.is_file()
    assert not (out_dir / "Wdg_001").exists()

    sbc_text = sbc_hdr.read_text(encoding="utf-8")
    assert 'SBC_TAG "FROM_SBC"' in sbc_text
    assert 'OTHER_MCAL "FROM_MCAL_001"' in sbc_text

    mcal_text = mcal_hdr.read_text(encoding="utf-8")
    assert 'MCAL_TAG "FROM_MCAL_001"' in mcal_text
    assert 'OTHER_SBC "FROM_SBC"' in mcal_text

    assert "/* FROM_MCAL_001 */" in mcal_src.read_text(encoding="utf-8")
