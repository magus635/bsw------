"""Unit tests for Stage 1-3 code generation performance optimizations."""
from __future__ import annotations

import json
import logging
import pickle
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
from autosar_configurator.generator.eb.renderer import (
    _find_top_level_op_cached,
    _parse_condition_cached,
    _split_top_level_cached,
)
from autosar_configurator.generator.eb.symbol_table import ConfigurationNode, SymbolTable
from autosar_configurator.generator.eb.xpath_engine import (
    _find_comparison_op_cached,
    _find_operator_outside_context_cached,
    _find_pred_arith_op_cached,
    _find_word_outside_context_cached,
    _is_condition_cached,
    _parse_path_static_cached,
)
from autosar_configurator.generator.eb_template_engine import build_shared_eb_symbol_table
from autosar_configurator.generator.generator import CodeGenerator
from autosar_configurator.generator.parallel_runner import (
    ModuleTaskSpec,
    _group_tasks_by_output_dir,
    default_worker_count,
    estimate_module_cost,
    run_parallel_generation,
)


def _make_module(name: str, val: str):
    mdef = EcucModuleDef(short_name=name, definition_ref=f"/Vendor/{name}")
    cdef = EcucContainerDef(
        short_name=f"{name}General",
        definition_ref=f"/Vendor/{name}/{name}General",
    )
    pdef = EcucParameterDef(
        short_name="Mode",
        param_type=EcucParameterType.STRING,
        definition_ref=f"/Vendor/{name}/{name}General/Mode",
        default_value="DEFAULT",
    )
    cdef.parameters["Mode"] = pdef
    mdef.containers[cdef.short_name] = cdef

    cfg = EcucModuleConfiguration(short_name=name, definition_ref=f"/Vendor/{name}")
    cval = EcucContainerValue(
        short_name=f"{name}General",
        definition_ref=f"/Vendor/{name}/{name}General",
    )
    cval.set_parameter_value("Mode", val, f"/Vendor/{name}/{name}General/Mode")
    cfg.add_container(cval)
    return mdef, cfg


def test_symbol_table_ref_cache_invalidation_and_pickle():
    st = SymbolTable()
    root = ConfigurationNode(short_name="Mcu", node_type="module", path="/Mcu")
    child = ConfigurationNode(short_name="ClockCfg", node_type="container", path="/Mcu/ClockCfg")
    leaf = ConfigurationNode(short_name="CanClk", node_type="parameter", path="/Mcu/ClockCfg/CanClk", value="40000000")
    child.add_child(leaf)
    root.add_child(child)
    st.register_module("Mcu", root)

    # First lookup populates cache; second hits cache
    hit1 = st.resolve_reference("/AUTOSAR/Mcu/clockcfg/CANCLK")
    hit2 = st.resolve_reference("/AUTOSAR/Mcu/clockcfg/CANCLK")
    assert hit1 is leaf
    assert hit2 is leaf
    assert st.resolve_reference("/Mcu/DoesNotExist") is None

    # Adding a new node directly into _path_index auto-invalidates cache
    new_node = ConfigurationNode(short_name="DoesNotExist", node_type="parameter", path="/Mcu/DoesNotExist", value="1")
    root.add_child(new_node)
    st._path_index[new_node.path] = new_node
    assert st.resolve_reference("/Mcu/DoesNotExist") is new_node

    # SymbolTable pickles cleanly across spawn workers (RLock excluded and recreated)
    restored = pickle.loads(pickle.dumps(st, protocol=pickle.HIGHEST_PROTOCOL))
    assert restored.resolve_reference("/AUTOSAR/Mcu/clockcfg/CANCLK").value == "40000000"
    assert restored._lock is not None


def test_stage2_cached_expression_and_xpath_parsers():
    assert _split_top_level_cached("($a = 1) or ($b = 2)", ("or",)) == ("($a = 1)", "($b = 2)")
    assert _split_top_level_cached("bit:or($a, $b)", ("or",)) == ()
    assert _find_top_level_op_cached("10 + 20 - 5", ("+", "-")) == ("-", "10 + 20 ", " 5")
    assert _find_top_level_op_cached("substring-after($x, '-')", ("+", "-")) is None
    assert _parse_condition_cached("($x != 0) and ($y = 'OK')") == ("and", ("($x != 0)", "($y = 'OK')"))
    assert _find_operator_outside_context_cached("a[b=1] = 2", "=") == 7
    assert _find_word_outside_context_cached("A[x or y] and B", "and") == 10


def test_stage3_parallel_runner_generates_modules_in_lpt_order(tmp_path: Path):
    mods = {
        "ModA": _make_module("ModA", "VAL_A"),
        "ModB": _make_module("ModB", "VAL_B"),
        "ModC": _make_module("ModC", "VAL_C"),
        "ModD": _make_module("ModD", "VAL_D"),
    }
    tpl_root = tmp_path / "templates"
    for name in mods:
        inc = tpl_root / name / "include"
        inc.mkdir(parents=True)
        (inc / f"{name}_Cfg.h").write_text(
            f'#define {name.upper()}_MODE "[!node:value(./{name}General/Mode)!]"\n',
            encoding="utf-8",
        )

    shared = build_shared_eb_symbol_table(mods, strict=False)
    out_dir = tmp_path / "gen"
    specs = [
        ModuleTaskSpec(
            name=name,
            out_path=str(out_dir),
            project_template_dir=str(tpl_root),
            project_root=str(tmp_path),
            estimated_cost=estimate_module_cost(name, cfg, (tpl_root,)),
        )
        for name, (_d, cfg) in mods.items()
    ]

    completed = []
    outcomes = run_parallel_generation(
        specs,
        mods,
        shared_eb_context=shared,
        max_workers=2,
        on_module_done=completed.append,
    )
    assert len(outcomes) == 4
    assert len(completed) == 4
    assert all(o.status == "GEN" for o in outcomes)
    for name in mods:
        txt = (out_dir / name / "include" / f"{name}_Cfg.h").read_text(encoding="utf-8")
        assert f'#define {name.upper()}_MODE "VAL_{name[-1]}"' in txt


def test_stage3_parallel_runner_serializes_shared_output_dir_modules():
    """Modules sharing the same module_def.short_name (e.g. Wdg + Wdg_001) must be grouped in order."""
    wdg_def, wdg_cfg = _make_module("Wdg", "SBC")
    wdg001_def = EcucModuleDef(short_name="Wdg", definition_ref="/THA6/Wdg")
    wdg001_cfg = EcucModuleConfiguration(short_name="Wdg_001", definition_ref="/THA6/Wdg")
    can_def, can_cfg = _make_module("Can", "CAN")

    all_configs = {
        "Wdg": (wdg_def, wdg_cfg),
        "Wdg_001": (wdg001_def, wdg001_cfg),
        "Can": (can_def, can_cfg),
    }
    specs = [
        ModuleTaskSpec(name="Wdg", out_path="/tmp/gen"),
        ModuleTaskSpec(name="Can", out_path="/tmp/gen"),
        ModuleTaskSpec(name="Wdg_001", out_path="/tmp/gen"),
    ]
    groups = _group_tasks_by_output_dir(specs, all_configs)
    group_names = [[s.name for s in g] for g in groups]
    assert ["Wdg", "Wdg_001"] in group_names
    assert ["Can"] in group_names
    assert len(groups) == 2


def test_p1_worker_count_respects_makespan_and_memory_budget():
    # Dominant single task (1000 vs 3*100 -> total 1300 / 1000 -> ceil = 2)
    assert default_worker_count(10, task_costs=[1000, 100, 100, 100]) <= 2
    # Very large payload (40 MB -> ~320 MB/worker) stays within 768 MB budget (<= 2)
    assert default_worker_count(
        20,
        payload_bytes=40 * 1024 * 1024,
        memory_budget_bytes=768 * 1024 * 1024,
    ) <= 2


def test_p1_parallel_runner_forwards_child_warnings_and_builds_worker_symbol_table(tmp_path: Path, caplog):
    mods = {
        "ModA": _make_module("ModA", "VAL_A"),
        "ModFail": _make_module("ModFail", "VAL_F"),
        "ModMissingTpl": _make_module("ModMissingTpl", "VAL_B"),
    }
    tpl_root = tmp_path / "templates"
    inc_a = tpl_root / "ModA" / "include"
    inc_a.mkdir(parents=True)
    (inc_a / "ModA_Cfg.h").write_text(
        '#define MODA_MODE "[!node:value(./ModAGeneral/Mode)!]"\n',
        encoding="utf-8",
    )
    inc_f = tpl_root / "ModFail" / "include"
    inc_f.mkdir(parents=True)
    (inc_f / "ModFail_Cfg.h").write_text(
        '[!ERROR "custom child error from ModFail"!]\n',
        encoding="utf-8",
    )

    out_dir = tmp_path / "gen"
    specs = [
        ModuleTaskSpec(
            name=name,
            out_path=str(out_dir),
            project_template_dir=str(tpl_root),
            project_root=str(tmp_path),
            estimated_cost=estimate_module_cost(name, cfg, (tpl_root,)),
        )
        for name, (_d, cfg) in mods.items()
    ]

    with caplog.at_level(logging.WARNING, logger="autosar_configurator"):
        outcomes = run_parallel_generation(
            specs,
            mods,
            shared_eb_build_args={
                "active_variant": None,
                "project_variants": None,
                "template_module_names": ["ModA", "ModFail"],
                "strict": False,
            },
            max_workers=2,
        )

    by_name = {o.name: o for o in outcomes}
    assert by_name["ModA"].status == "GEN"
    assert by_name["ModFail"].status == "FAIL"
    assert by_name["ModMissingTpl"].status == "SKIP"
    # Worker-local SymbolTable resolved ModA value properly
    assert '#define MODA_MODE "VAL_A"' in (out_dir / "ModA" / "include" / "ModA_Cfg.h").read_text(encoding="utf-8")
    # Child-process WARNING & ERROR logs were captured in outcome.logs AND replayed into parent logging
    assert any("No templates found for module ModMissingTpl" in msg for _, _, msg in by_name["ModMissingTpl"].logs)
    assert any("No templates found for module ModMissingTpl" in rec.getMessage() for rec in caplog.records)
    assert any("custom child error from ModFail" in msg for _, _, msg in by_name["ModFail"].logs)
    assert any("custom child error from ModFail" in rec.getMessage() for rec in caplog.records)


def test_p2_symbol_table_freeze_and_controlled_mutation():
    st = SymbolTable()
    root = ConfigurationNode(short_name="Mcu", node_type="module", path="/Mcu")
    child = ConfigurationNode(short_name="Clk", node_type="parameter", path="/Mcu/Clk", value="100")
    root.add_child(child)
    st.register_module("Mcu", root)
    st.freeze()

    assert st.is_frozen is True
    with pytest.raises(RuntimeError):
        root.add_child(ConfigurationNode(short_name="Bad", node_type="parameter", path="/Mcu/Bad", value="1"))
    with pytest.raises(RuntimeError):
        st.register_module("Other", ConfigurationNode(short_name="Other", node_type="module", path="/Other"))
    with pytest.raises(RuntimeError):
        st.clear()

    # Negative lookup cached, then controlled mutation adds node and invalidates cache
    assert st.resolve_reference("/Mcu/Added") is None
    with st.allow_mutation():
        added = ConfigurationNode(short_name="Added", node_type="parameter", path="/Mcu/Added", value="42")
        root.add_child(added)
        st._path_index[added.path] = added
    assert st.is_frozen is True
    assert st.resolve_reference("/Mcu/Added") is added
    with pytest.raises(RuntimeError):
        added.add_child(ConfigurationNode(short_name="Sub", node_type="parameter", path="/Mcu/Added/Sub"))


def test_p2_outputs_json_collision_merges_parallel_groups(tmp_path: Path):
    mod_x = _make_module("ModX", "X")
    mod_y = _make_module("ModY", "Y")
    mod_z = _make_module("ModZ", "Z")
    all_cfgs = {"ModX": mod_x, "ModY": mod_y, "ModZ": mod_z}

    tpl_root = tmp_path / "templates"
    for name in ("ModX", "ModY"):
        d = tpl_root / name
        d.mkdir(parents=True)
        (d / "outputs.json").write_text(
            json.dumps({"outputs": [{"template": "a.h", "output": "../Shared/Common.h"}]}),
            encoding="utf-8",
        )
    (tpl_root / "ModZ").mkdir(parents=True)

    specs = [
        ModuleTaskSpec(name="ModX", out_path=str(tmp_path / "gen"), project_template_dir=str(tpl_root)),
        ModuleTaskSpec(name="ModZ", out_path=str(tmp_path / "gen"), project_template_dir=str(tpl_root)),
        ModuleTaskSpec(name="ModY", out_path=str(tmp_path / "gen"), project_template_dir=str(tpl_root)),
    ]
    groups = _group_tasks_by_output_dir(specs, all_cfgs)
    group_names = [[s.name for s in g] for g in groups]
    assert ["ModX", "ModY"] in group_names
    assert ["ModZ"] in group_names


def test_p2_cached_xpath_parsers():
    assert _is_condition_cached("A = 1") is True
    assert _is_condition_cached("node:exists(./Foo)") is True
    assert _is_condition_cached("McuGeneral/Clock") is False
    assert _find_pred_arith_op_cached("$a + 1", 0) == (3, 1, "+")
    assert _find_pred_arith_op_cached("$a * 2", 1) == (3, 1, "*")
    assert _find_comparison_op_cached("Name != 'Foo'") == (5, "!=")
    segs = _parse_path_static_cached("A/B[Name = 'x']/C")
    assert [s["name"] for s in segs] == ["A", "B", "C"]
    assert segs[1]["predicates"] == ("Name = 'x'",)


def test_p2_cross_module_incremental_cache_invalidation(tmp_path: Path):
    mods = {
        "ModA": _make_module("ModA", "A1"),
        "ModB": _make_module("ModB", "B1"),
        "ModC": _make_module("ModC", "C1"),
    }
    tpl_root = tmp_path / "templates"
    inc_a = tpl_root / "ModA" / "include"
    inc_a.mkdir(parents=True)
    macro_file = tpl_root / "ModA" / "Shared.m"
    macro_file.write_text('[!VAR "TAG" = "\'V1\'"!]', encoding="utf-8")
    (inc_a / "ModA_Cfg.h").write_text(
        '[!INCLUDE "Shared.m"!]\n'
        '#define TAG [!"$TAG"!]\n'
        '#define A_VAL "[!node:value(./ModAGeneral/Mode)!]"\n'
        '#define B_VAL "[!node:value(as:modconf(\'ModB\')/ModBGeneral/Mode)!]"\n',
        encoding="utf-8",
    )

    out_dir = tmp_path / "gen"

    def _run(force: bool = False):
        gen = CodeGenerator(
            mods["ModA"][0],
            mods["ModA"][1],
            project_template_dir=tpl_root,
            all_configurations=mods,
            project_root=tmp_path,
        )
        ok = gen.generate_all(out_dir, force=force)
        assert ok is True
        return gen

    # 1. Cold generation
    g1 = _run()
    assert g1.last_status == "generated"
    out_file = out_dir / "ModA" / "include" / "ModA_Cfg.h"
    assert '#define B_VAL "B1"' in out_file.read_text(encoding="utf-8")
    # Cache manifest must live under project_root/.bsw_codegen_cache, never inside gen/
    assert not list(out_dir.rglob("*.json"))
    assert (tmp_path / ".bsw_codegen_cache").is_dir()

    # 2. Immediate repeat -> cache hit
    g2 = _run()
    assert g2.last_status == "cached"

    # 3. Mutate UNRELATED module ModC -> ModA still hits cache
    mods["ModC"][1].containers[0].parameter_values["Mode"].value = "C2"
    g3 = _run()
    assert g3.last_status == "cached"

    # 4. Mutate DEPENDENCY module ModB -> ModA invalidates and regenerates!
    mods["ModB"][1].containers[0].parameter_values["Mode"].value = "B2"
    g4 = _run()
    assert g4.last_status == "generated"
    assert '#define B_VAL "B2"' in out_file.read_text(encoding="utf-8")

    # 5. Edit included macro Shared.m -> ModA invalidates and regenerates!
    macro_file.write_text('[!VAR "TAG" = "\'V2\'"!]', encoding="utf-8")
    g5 = _run()
    assert g5.last_status == "generated"
    assert "#define TAG V2" in out_file.read_text(encoding="utf-8")

    # 6. Delete output file on disk -> ModA invalidates and regenerates!
    out_file.unlink()
    g6 = _run()
    assert g6.last_status == "generated"
    assert out_file.is_file()
