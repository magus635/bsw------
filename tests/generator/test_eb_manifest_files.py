"""Opt-in EB manifest output handling, independent of any vendor package."""
import json

import pytest

from autosar_configurator.core.model.configuration_model import EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.generator import CodeGenerator


def _generator(tmp_path, text, **options):
    folder = tmp_path / "templates/Example"
    folder.mkdir(parents=True)
    (folder / "Example_Cfg.h").write_text("/* companion */\n", encoding="utf-8")
    (folder / "stream.m").write_text('[!VAR "v"="1"!][!//\n' + text, encoding="utf-8")
    entry = {"template": "stream.m", "output": "Stream.h", "rel_dir": "include", **options}
    (folder / "outputs.json").write_text(json.dumps({"outputs": [entry]}), encoding="utf-8")
    return CodeGenerator(
        EcucModuleDef(short_name="Example", definition_ref="/Test/Example"),
        EcucModuleConfiguration(short_name="Example", definition_ref="/Test/Example"),
        project_template_dir=tmp_path / "templates",
    )


@pytest.mark.parametrize("flat", [True, False])
def test_eb_emits_named_outputs(tmp_path, flat):
    gen = _generator(tmp_path, '[!FOR "i"="1" TO "2"!][!//\n'
                     '@@FILE Data_[!"num:i($i)"!].h\n'
                     '#define ENTRY [!"num:i($i)"!]\n[!ENDFOR!][!//\n', split_files=True)
    dest = tmp_path / "out"
    assert gen.generate_all(dest, flat=flat), gen.last_error
    folder = (dest if flat else dest / "Example") / "include"
    assert sorted(f.name for f in folder.iterdir()) == ["Data_1.h", "Data_2.h", "Example_Cfg.h"]
    assert (folder / "Data_2.h").read_text(encoding="utf-8") == "#define ENTRY 2\n"


@pytest.mark.parametrize("content", [
    "text before the first marker\n@@FILE valid.h\n",
    "@@FILE ../outside.h\n",
    "@@FILE C:\\outside.h\n",
    "@@FILE child/file.h\n",
    "@@FILE CON.h\n",
    "@@FILE not_a_header.c\n",
    "@@FILE duplicate.h\na\n@@FILE DUPLICATE.h\nb\n",
    "@@FILE eXample_Cfg.h\ncollision with the ordinary template\n",
])
def test_bad_stream_rejects_whole_module_without_writes(tmp_path, content):
    gen = _generator(tmp_path, content, split_files=True)
    dest = tmp_path / "out"
    old = dest / "Example/include/Example_Cfg.h"
    old.parent.mkdir(parents=True)
    old.write_bytes(b"old")
    assert not gen.generate_all(dest)
    assert gen.last_error
    assert [f for f in dest.rglob("*") if f.is_file()] == [old]
    assert old.read_bytes() == b"old"


@pytest.mark.parametrize("options,exists", [
    ({}, True), ({"skip_empty": True}, False), ({"split_files": True}, False),
])
def test_empty_output_is_optional_only_if_requested(tmp_path, options, exists):
    gen = _generator(tmp_path, '[!IF "false()"!]absent[!ENDIF!]\n', **options)
    assert gen.generate_all(tmp_path / "gen"), gen.last_error
    assert (tmp_path / "gen/Example/include/Stream.h").exists() is exists


def test_ordinary_output_keeps_marker_text(tmp_path):
    gen = _generator(tmp_path, "@@FILE Original.h\ncontent\n")
    assert gen.generate_all(tmp_path / "gen"), gen.last_error
    out = tmp_path / "gen/Example/include/Stream.h"
    assert out.read_text(encoding="utf-8") == "@@FILE Original.h\ncontent\n"
