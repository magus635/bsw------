from pathlib import Path

import pytest

from autosar_configurator.generator.eb.renderer import Renderer
from autosar_configurator.generator.eb.symbol_table import ConfigurationNode


_COM_TEMPLATES = Path(__file__).resolve().parents[3] / "project5/StartApplication/templates/Com"


def _render_com_macro(fragment, body):
    if not (_COM_TEMPLATES / fragment).is_file():
        pytest.skip("StartApplication Com templates are maintained in the project5 working copy")
    renderer = Renderer(strict=True, template_dir=_COM_TEMPLATES)
    renderer.symbol_table.register_module("Com", ConfigurationNode("Com", "module", "/Com"))
    return renderer.render(f'[!INCLUDE "{fragment}"!][!//\n{body}', module_name="Com").strip()


def _pack_initial_bytes(images, names, deduplicate):
    records = "|" + "".join(f"{index}={image.hex().upper()}|" for index, image in enumerate(images))
    keys = "|" + "".join(f"{index}={name}|" for index, name in enumerate(names))
    enabled = str(deduplicate).lower()
    result = _render_com_macro("Com_TxImage.m", f'''[!CODE!][!//
[!CALL "Com_PackTxImages", "Images" = "'{records}'", "Keys" = "'{keys}'", "Count" = "{len(images)}", "Dedup" = "'{enabled}'"!][!//
[!"$txPackedImage"!]
[!"$txPackedOffsets"!]
[!ENDCODE!]
''')
    image, offsets = result.splitlines()
    return bytes.fromhex(image), [int(entry.split("=")[1]) for entry in offsets.strip("|").split("|")]


def test_tx_initial_value_compaction_preserves_every_pdu_image():
    names = ["Empty", "Lin", "Periodic", "Triggered", "Ungrouped"]
    images = [bytes(1), bytes.fromhex("0000f0"), bytes(8),
              bytes.fromhex("1f0000003f0000"), bytes(6)]

    rom, offsets = _pack_initial_bytes(images, names, deduplicate=True)

    assert rom == bytes.fromhex("1f0000003f000000000000000000f0")
    assert offsets == [1, 12, 5, 0, 7]
    assert [rom[start:start + len(image)] for start, image in zip(offsets, images)] == images


def test_tx_initial_value_compaction_can_be_disabled():
    images = [bytes(3), bytes(1), bytes.fromhex("0320")]

    rom, offsets = _pack_initial_bytes(images, ["A", "B", "C"], deduplicate=False)

    assert rom == b"".join(images)
    assert offsets == [0, 3, 4]


def test_nonconsecutive_column_preserves_its_field_name_in_the_accessor():
    result = _render_com_macro("Com_Layout.m", '''[!CODE!][!//
[!VAR "comGetters" = "'|'"!][!//
[!VAR "comSizes" = "'|'"!][!//
[!VAR "comConstNames" = "''"!][!//
[!VAR "comTableMeta" = "'|'"!][!//
[!VAR "comTableRows" = "'|'"!][!//
[!CALL "Com_Column", "Column" = "'TxIndex'", "Values" = "'3 9 6'"!][!//
[!CALL "Com_ColumnMacros"!][!//
[!ENDCODE!]
''')
    assert result == "#define Com_Cfg_TxIndex(Index) Com_TxIndexData[Index]"
