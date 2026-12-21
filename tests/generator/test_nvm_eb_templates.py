"""Read-only checks of the NvM EB pack against the THA6206 workspace."""
from pathlib import Path
import re

import pytest

from .storage_eb_fixture import (
    REFERENCE, add_ea, container, generate, generator, lines, model, set_values, workspace,
)

_OUTPUTS = {"include/NvM_Cfg.h", "include/NvM_PrivateCbk.h",
            "include/NvM_PrivateCfg.h", "src/NvM_Cfg.c"}


def test_all_nv_headers_and_source_match_vector(workspace, model, tmp_path):
    if not (REFERENCE / "NvM_Cfg.c").is_file():
        pytest.skip("Vector NvM reference project not installed")
    gen = generator(workspace, model)
    templates = gen.get_template_info("NvM")
    assert len(templates) == 4 and all(t["engine"] == "EB" for t in templates)
    first = generate(workspace, model, tmp_path)
    assert {p.relative_to(first).as_posix() for p in first.rglob("*") if p.is_file()} == _OUTPUTS
    for rel in _OUTPUTS:
        assert lines(first / rel) == lines(REFERENCE / Path(rel).name), rel
    model["NvM"][1].containers.reverse()
    again = tmp_path / "flat"
    assert gen.generate_all(again, flat=True), gen.last_error
    for rel in _OUTPUTS:
        assert (first / rel).read_bytes() == (again / rel).read_bytes()


def test_fee_target_and_immediate_buffer(workspace, model, tmp_path):
    set_values(container(model, "NvMCommon"), NvMSizeImmediateJobQueue=3,
               NvMJobPrioritization=True, NvMDevErrorDetect=False, NvMSafeBswChecks=True)
    set_values(container(model, "StartApplication_NvMBlock1"), NvMBlockCrcType="NVM_CRC32",
               NvMNvBlockLength=6, NvMBlockJobPriority=0)
    set_values(container(model, "FeeStartApplication_NvmBlock1", "Fee"),
               FeeBlockNumber=288, FeeBlockSize=10, FeeImmediateData=True)
    base = generate(workspace, model, tmp_path)
    header = (base / "include/NvM_Cfg.h").read_text()
    private = (base / "include/NvM_PrivateCfg.h").read_text()
    source = (base / "src/NvM_Cfg.c").read_text()
    assert "NVM_DEV_ERROR_DETECT (STD_ON)" in header
    assert "NVM_DEV_ERROR_REPORT (STD_OFF)" in header
    assert "NVM_INTERNAL_IMMEDIATE_DATA_BUFFER_LENGTH 10u" in header
    assert "NVM_INTERNAL_BUFFER_LENGTH 4u" in header
    assert re.search(r"NVM_SIZE_IMMEDIATE_JOB_QUEUE\s+\(3u\)", private)
    assert "NVM_USE_CRC32 STD_ON" in private
    assert re.search(r"0x0010u,\s*2u,\s*2u,", source)
    assert re.search(r"0x0120u,\s*6u,\s*6u,", source)
    assert "0x00D0u" not in source


def test_memif_and_nvm_use_same_device_infix(workspace, model, tmp_path):
    model["Fee"][1].definition_ref = "/MICROSAR/Fee_99_Alternate/Fee"
    container(model, "FeeGeneral", "Fee").short_name = "StorageGeneral"
    device = container(model, "MemIfMemHwA", "MemIf")
    reference = device.reference_values["MemIfMemHwARef"]
    reference.value_ref = "/ActiveEcuC/Fee/StorageGeneral"
    reference.target = None
    add_ea(model)
    nvm = generate(workspace, model, tmp_path)
    memif = generate(workspace, model, tmp_path, "MemIf")
    assert (nvm / "src/NvM_Cfg.c").read_text().count("MEMIF_Fee_99_Alternate,") == 13
    header = (memif / "include/MemIf_Cfg.h").read_text()
    assert "MEMIF_Ea (0u)" in header
    assert "MEMIF_Fee_99_Alternate (1u)" in header
    assert "MEMIF_NUMBER_OF_DEVICES (2u)" in header


@pytest.mark.parametrize("module,block,param,value,reason", [
    ("NvM", "StartApplication_NvMBlock2", "NvMNvramBlockIdentifier", 2, "contiguous ID"),
    ("Fee", "FeeStartApplication_NvmBlock1", "FeeBlockNumber", 209, "aligned to 16"),
    ("Fee", "FeeStartApplication_NvmBlock1", "FeeBlockSize", 4, "needs 3 bytes"),
    ("NvM", "NvMConfigBlock", "NvMNvBlockNum", 1, "management type"),
    ("NvM", "StartApplication_NvMBlock1", "NvMBlockUseSyncMechanism", True, "synchronization callback"),
])
def test_invalid_nvm_does_not_partially_write(workspace, model, tmp_path,
                                              module, block, param, value, reason):
    set_values(container(model, block, module), **{param: value})
    previous = tmp_path / "NvM/include/NvM_Cfg.h"
    previous.parent.mkdir(parents=True)
    previous.write_bytes(b"unchanged")
    gen = generator(workspace, model)
    assert not gen.generate_all(tmp_path)
    assert reason in gen.last_error
    assert previous.read_bytes() == b"unchanged"
    assert [f for f in tmp_path.rglob("*") if f.is_file()] == [previous]
