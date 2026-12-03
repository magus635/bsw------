"""Generate DaVinci Configurator Classic reference outputs for vBRS parity tests.

Copies a Vector StartApplication sample to a temporary folder, updates the copied
.dpa's <SIP> path, applies one declarative vBRS mutation per matrix case, runs
`DVCfgCmd -g -m /MICROSAR/vBRS`, strips the Vector copyright/license/BETA header
comment blocks, and stores the normalised file bodies under
`tests/fixtures/vbrs/<case>/`.

All external paths come from environment variables (or CLI flags); nothing under
`D:\\davinci` is ever modified.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence
from lxml import etree

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_FIXTURE_ROOT = REPO_ROOT / "tests" / "fixtures" / "vbrs"

OUTPUT_FILES = (
    ("GenData/vBrsCfg.h", "vBrsCfg.h"),
    ("GenData/vBrs_Lcfg.h", "vBrs_Lcfg.h"),
    ("GenData/vBrs_Lcfg.c", "vBrs_Lcfg.c"),
    ("Makefile.config.generated", "Makefile.config.generated"),
)

# Leading Vector C block comments (COPYRIGHT/LICENSE/FILE DESCRIPTION, BETA VERSION, Please note)
# or our own tool header block comments at the very top of C/H files.
_C_LEADING_BLOCK = re.compile(r"\A(?:\s*/\*.*?\*/\s*)+", re.DOTALL)
_MK_LEADING_HEADER = re.compile(r"\A(?:#={5,}.*?#={5,}\r?\n)", re.DOTALL)


def strip_file_header(text: str, filename: str) -> str:
    """Strip leading copyright/file-description/disclaimer header block(s) and normalise LF.

    Used identically on both DaVinci reference outputs and our EB template outputs
    so byte-for-byte parity compares the entire functional body (including inline
    explanatory comments).
    """
    normalised = text.replace("\r\n", "\n").replace("\r", "\n")
    if filename.endswith((".h", ".c")):
        # Strip leading banner/license/BETA/disclaimer block comments up to first preprocessor directive
        lines = normalised.splitlines(keepends=True)
        idx = 0
        while idx < len(lines):
            stripped = lines[idx].strip()
            if not stripped:
                idx += 1
                continue
            if stripped.startswith("/*"):
                # Advance until closing */
                while idx < len(lines) and "*/" not in lines[idx]:
                    idx += 1
                idx += 1
                continue
            break
        return "".join(lines[idx:])
    # Makefile.config.generated: DaVinci emits no file header (starts with blank line + #----);
    # our own template may emit a leading '#==== ... #====' tool banner which we strip here.
    stripped_mk = _MK_LEADING_HEADER.sub("", normalised)
    return stripped_mk


@dataclass(frozen=True)
class MatrixCase:
    name: str
    description: str
    # "container_short_name/param_name" -> value (or list[str] for multi-valued params)
    params: Dict[str, Any] = field(default_factory=dict)
    # "container_short_name/ref_name" -> target path
    refs: Dict[str, str] = field(default_factory=dict)
    # Companion project mutations required for DaVinci consistency validation
    os_single_core: bool = False
    os_scalability_class: Optional[str] = None
    os_use_case: Optional[str] = None
    os_add_virtualization: bool = False
    os_counter_ticks_per_base: Optional[int] = None
    vlinkgen_64bit: Optional[bool] = None


MATRIX_CASES: Sequence[MatrixCase] = (
    MatrixCase(
        name="sample_default",
        description="StartApplication THA6206 baseline sample",
    ),
    MatrixCase(
        name="single_core_minimal",
        description="Single-core Os, MultiCore=false, FirstInstance=false, HypervisorGuest=true, THUMB, FPU=false",
        params={
            "vBRSGeneral/vBRSEnableMultiCoreSupport": False,
            "vBRSGeneral/vBRSFirstInstance": False,
            "vBRSGeneral/vBRSHypervisorGuest": True,
            "vBRSHwConfig/vBRSCompilerInstructionSet": "THUMB",
            "vBRSHwConfig/vBRSCompilerEnableFPU": False,
        },
        os_single_core=True,
        os_add_virtualization=True,
    ),
    MatrixCase(
        name="fbl_ram_excvec",
        description="ExecutionInstance=FBL, FblSupportEcuMInit=false, FblSupportExceptionTableInRam=true, SafeContext=true",
        params={
            "vBRSGeneral/vBRSExecutionInstance": "FBL",
            "vBRSGeneral/vBRSFblSupportEcuMInit": False,
            "vBRSGeneral/vBRSFblSupportExceptionTableInRam": True,
            "vBRSGeneral/vBRSEnableSafeContextSupport": True,
        },
        os_scalability_class="SC3",
    ),
    MatrixCase(
        name="fbl_with_ecum",
        description="ExecutionInstance=BM_FBL, FblSupportEcuMInit=true, FblSupportExceptionTableInRam=false",
        params={
            "vBRSGeneral/vBRSExecutionInstance": "BM_FBL",
            "vBRSGeneral/vBRSFblSupportEcuMInit": True,
            "vBRSGeneral/vBRSFblSupportExceptionTableInRam": False,
        },
    ),
    MatrixCase(
        name="bm_interrupt_only",
        description="ExecutionInstance=BM with OsUseCase=INTERRUPT_ONLY",
        params={
            "vBRSGeneral/vBRSExecutionInstance": "BM",
            "vBRSGeneral/vBRSFblSupportEcuMInit": False,
            "vBRSGeneral/vBRSFblSupportExceptionTableInRam": False,
        },
        os_use_case="INTERRUPT_ONLY",
    ),
    MatrixCase(
        name="hsm_64bit_patterns",
        description="ExecutionInstance=HSM, 64-bit init patterns (ULL), DisableMemoryInitGlobally=true, non-zero hex patterns",
        params={
            "vBRSGeneral/vBRSExecutionInstance": "HSM",
            "vBRSMemoryInit/vBRSInitEnable64BitInitPattern": True,
            "vBRSMemoryInit/vBRSDisableMemoryInitGlobally": True,
            "vBRSMemoryInit/vBRSInitPatternBlocks": 0xDEADBEEF,
            "vBRSMemoryInit/vBRSInitPatternHardResetBlocks": 0x12345678,
            "vBRSMemoryInit/vBRSInitPatternAreas": 0xA5A5A5A5,
            "vBRSMemoryInit/vBRSInitPatternHardResetAreas": 0x5A5A5A5A,
        },
        vlinkgen_64bit=True,
    ),
    MatrixCase(
        name="hsm_updater_hw_pins",
        description="ExecutionInstance=HSM_Updater, LED/Custom/WD pins with Dio refs + Port/Watchdog/PLL/PreferPLLWatchdogInit",
        params={
            "vBRSGeneral/vBRSExecutionInstance": "HSM_Updater",
            "vBRSGeneral/vBRSEnableSupportLEDs": True,
            "vBRSGeneral/vBRSEnableSupportToggleCustomPin": True,
            "vBRSGeneral/vBRSEnableSupportToggleWdPin": True,
            "vBRSHwConfig/vBRSEnablePortHandling": True,
            "vBRSHwConfig/vBRSEnableWatchdogHandling": True,
            "vBRSHwConfig/vBRSEnablePLLClocksHandling": True,
            "vBRSHwConfig/vBRSPreferPLLWatchdogInit": True,
        },
        refs={
            "vBRSGeneral/vBRSToggleLEDDioChannel": "/Dio/Dio/DioConfig/DioPort_0/GPT_TEST",
            "vBRSGeneral/vBRSToggleCustomPinDioChannel": "/Dio/Dio/DioConfig/DioPort_0/GPT_TEST",
            "vBRSGeneral/vBRSToggleWdPinDioChannel": "/Dio/Dio/DioConfig/DioPort_0/GPT_TEST",
        },
    ),
    MatrixCase(
        name="hypervisor_hz_usercode",
        description="ExecutionInstance=Hypervisor, non-MHz clocks (Hz), UserConfigFile, CompilerPath, ProjectName, multiline MakefileUserCode",
        params={
            "vBRSGeneral/vBRSExecutionInstance": "Hypervisor",
            "vBRSGeneral/vBRSUserConfigFile": "UserBrsCfg.h",
            "vBRSHwConfig/vBRSOscClock": 12500000,
            "vBRSHwConfig/vBRSTimebaseClock": 399500000,
            "vBRSHwConfig/vBRSPeriphClock": 12500000,
            "vBRSHwConfig/vBRSCompilerPath": "C:\\ArmCompiler",
            "vBRSHwConfig/vBRSProjectName": "Tha6206Demo",
            "vBRSHwConfig/vBRSMakefileUserCode": [
                "USER_CFLAGS += -DFOO\nUSER_LDFLAGS += --datacompressor=off"
            ],
        },
        os_counter_ticks_per_base=12500,
    ),
    MatrixCase(
        name="fbl_updater_evalboard",
        description="ExecutionInstance=FBL_Updater with vBRSEvaluationBoard ref to THA6206",
        params={
            "vBRSGeneral/vBRSExecutionInstance": "FBL_Updater",
        },
        refs={
            "vBRSHwConfig/vBRSEvaluationBoard": "/ActiveEcuC/vBRS/vBRSHwConfig/THA6206",
        },
    ),
    MatrixCase(
        name="flash_driver",
        description="ExecutionInstance=FlashDriver (FirstInstance=false; omits vBrs_Lcfg.c from Makefile.config.generated)",
        params={
            "vBRSGeneral/vBRSExecutionInstance": "FlashDriver",
            "vBRSGeneral/vBRSFirstInstance": False,
        },
    ),
)

_PARAM_DEST_AND_TAG = {
    "vBRSUserConfigFile": ("ECUC-TEXTUAL-PARAM-VALUE", "ECUC-STRING-PARAM-DEF"),
    "vBRSExecutionInstance": ("ECUC-TEXTUAL-PARAM-VALUE", "ECUC-ENUMERATION-PARAM-DEF"),
    "vBRSCompilerInstructionSet": ("ECUC-TEXTUAL-PARAM-VALUE", "ECUC-ENUMERATION-PARAM-DEF"),
    "vBRSCompilerPath": ("ECUC-TEXTUAL-PARAM-VALUE", "ECUC-STRING-PARAM-DEF"),
    "vBRSProjectName": ("ECUC-TEXTUAL-PARAM-VALUE", "ECUC-STRING-PARAM-DEF"),
    "vBRSMakefileUserCode": ("ECUC-TEXTUAL-PARAM-VALUE", "ECUC-MULTILINE-STRING-PARAM-DEF"),
}


def _ar_ns(root: etree._Element) -> str:
    return root.nsmap.get(None, "http://autosar.org/schema/r4.0")


def _tag(ns: str, local: str) -> str:
    return f"{{{ns}}}{local}"


def apply_case_to_vbrs_ecuc(ecuc_path: Path, case: MatrixCase) -> None:
    """Mutate a *copied* StartApplication_vBRS_vBRS_ecuc.arxml in place."""
    parser = etree.XMLParser(resolve_entities=False, no_network=True, remove_blank_text=False)
    tree = etree.parse(str(ecuc_path), parser)
    root = tree.getroot()
    ns = _ar_ns(root)

    containers: Dict[str, etree._Element] = {}
    for ctr in root.xpath(".//*[local-name()='ECUC-CONTAINER-VALUE']"):
        sn = ctr.find(_tag(ns, "SHORT-NAME"))
        if sn is not None and sn.text:
            containers[sn.text.strip()] = ctr

    for path_key, value in case.params.items():
        ctr_name, param_name = path_key.split("/", 1)
        ctr = containers[ctr_name]
        pvals = ctr.find(_tag(ns, "PARAMETER-VALUES"))
        if pvals is None:
            pvals = etree.SubElement(ctr, _tag(ns, "PARAMETER-VALUES"))
        def_ref_text = f"/MICROSAR/vBRS/{ctr_name}/{param_name}"

        # Remove existing entries for this parameter
        for child in list(pvals):
            dref = child.find(_tag(ns, "DEFINITION-REF"))
            if dref is not None and (dref.text or "").strip().endswith("/" + param_name):
                pvals.remove(child)

        values_to_write = value if isinstance(value, list) else [value]
        if param_name in _PARAM_DEST_AND_TAG:
            elem_tag, dest = _PARAM_DEST_AND_TAG[param_name]
        elif isinstance(values_to_write[0], bool):
            elem_tag, dest = "ECUC-NUMERICAL-PARAM-VALUE", "ECUC-BOOLEAN-PARAM-DEF"
        elif isinstance(values_to_write[0], int):
            elem_tag, dest = "ECUC-NUMERICAL-PARAM-VALUE", "ECUC-INTEGER-PARAM-DEF"
        else:
            elem_tag, dest = "ECUC-TEXTUAL-PARAM-VALUE", "ECUC-STRING-PARAM-DEF"

        for val in values_to_write:
            p_elem = etree.SubElement(pvals, _tag(ns, elem_tag))
            d_elem = etree.SubElement(p_elem, _tag(ns, "DEFINITION-REF"), DEST=dest)
            d_elem.text = def_ref_text
            v_elem = etree.SubElement(p_elem, _tag(ns, "VALUE"))
            if isinstance(val, bool):
                v_elem.text = "true" if val else "false"
            else:
                v_elem.text = str(val)

    for path_key, target in case.refs.items():
        ctr_name, ref_name = path_key.split("/", 1)
        ctr = containers[ctr_name]
        rvals = ctr.find(_tag(ns, "REFERENCE-VALUES"))
        if rvals is None:
            rvals = etree.SubElement(ctr, _tag(ns, "REFERENCE-VALUES"))
        def_ref_text = f"/MICROSAR/vBRS/{ctr_name}/{ref_name}"

        for child in list(rvals):
            dref = child.find(_tag(ns, "DEFINITION-REF"))
            if dref is not None and (dref.text or "").strip().endswith("/" + ref_name):
                rvals.remove(child)

        r_elem = etree.SubElement(rvals, _tag(ns, "ECUC-REFERENCE-VALUE"))
        d_elem = etree.SubElement(r_elem, _tag(ns, "DEFINITION-REF"), DEST="ECUC-REFERENCE-DEF")
        d_elem.text = def_ref_text
        v_elem = etree.SubElement(r_elem, _tag(ns, "VALUE-REF"), DEST="ECUC-CONTAINER-VALUE")
        v_elem.text = target

    tree.write(str(ecuc_path), encoding="utf-8", xml_declaration=True, pretty_print=True)


def apply_companion_mutations(proj_copy: Path, case: MatrixCase) -> None:
    """Apply Os / vLinkGen companion edits on the copied project so DaVinci validation passes."""
    parser = etree.XMLParser(resolve_entities=False, no_network=True, remove_blank_text=False)

    os_ecuc = proj_copy / "Config" / "ECUC" / "StartApplication_Os_Os_ecuc.arxml"
    need_os = (
        case.os_single_core
        or case.os_scalability_class is not None
        or case.os_use_case is not None
        or case.os_add_virtualization
        or case.os_counter_ticks_per_base is not None
    )
    if need_os and os_ecuc.is_file():
        tree = etree.parse(str(os_ecuc), parser)
        root = tree.getroot()
        ns = _ar_ns(root)

        def _set_os_param(parent_def_suffix: str, param_name: str, value_text: str) -> None:
            for ctr in root.xpath(".//*[local-name()='ECUC-CONTAINER-VALUE']"):
                dref = ctr.find(_tag(ns, "DEFINITION-REF"))
                if dref is None or not (dref.text or "").strip().endswith(parent_def_suffix):
                    continue
                for p in ctr.xpath("./*[local-name()='PARAMETER-VALUES']/*"):
                    pd = p.find(_tag(ns, "DEFINITION-REF"))
                    pv = p.find(_tag(ns, "VALUE"))
                    if pd is not None and pv is not None and (pd.text or "").strip().endswith("/" + param_name):
                        pv.text = value_text

        if case.os_single_core:
            # Remove OsCore1 container and drop references pointing to OsCore1
            for ctr in list(root.xpath(".//*[local-name()='ECUC-CONTAINER-VALUE']")):
                sn = ctr.find(_tag(ns, "SHORT-NAME"))
                dref = ctr.find(_tag(ns, "DEFINITION-REF"))
                if sn is not None and sn.text == "OsCore1" and dref is not None and (dref.text or "").endswith("/Os/OsCore"):
                    parent = ctr.getparent()
                    if parent is not None:
                        parent.remove(ctr)
            for ref in list(root.xpath(".//*[local-name()='ECUC-REFERENCE-VALUE']")):
                vref = ref.find(_tag(ns, "VALUE-REF"))
                if vref is not None and (vref.text or "").strip().endswith("/OsCore1"):
                    parent = ref.getparent()
                    if parent is not None:
                        parent.remove(ref)
            _set_os_param("/Os/OsOS", "OsNumberOfCores", "1")

        if case.os_scalability_class is not None:
            _set_os_param("/Os/OsOS", "OsScalabilityClass", case.os_scalability_class)

        if case.os_use_case is not None:
            _set_os_param("/Os/OsOS", "OsUseCase", case.os_use_case)

        if case.os_counter_ticks_per_base is not None:
            _set_os_param("/Os/OsCounter", "OsCounterTicksPerBase", str(case.os_counter_ticks_per_base))

        if case.os_add_virtualization:
            containers_el = root.xpath(".//*[local-name()='ECUC-MODULE-CONFIGURATION-VALUES']/*[local-name()='CONTAINERS']")
            if containers_el:
                has_virt = any(
                    (c.find(_tag(ns, "SHORT-NAME")) is not None and c.find(_tag(ns, "SHORT-NAME")).text == "OsVirtualization")
                    for c in containers_el[0]
                )
                if not has_virt:
                    virt = etree.SubElement(containers_el[0], _tag(ns, "ECUC-CONTAINER-VALUE"))
                    etree.SubElement(virt, _tag(ns, "SHORT-NAME")).text = "OsVirtualization"
                    vd = etree.SubElement(virt, _tag(ns, "DEFINITION-REF"), DEST="ECUC-PARAM-CONF-CONTAINER-DEF")
                    vd.text = "/MICROSAR/Os/OsVirtualization"

        tree.write(str(os_ecuc), encoding="utf-8", xml_declaration=True, pretty_print=True)

    vlg_ecuc = proj_copy / "Config" / "ECUC" / "StartApplication_vLinkGen_vLinkGen_ecuc.arxml"
    if case.vlinkgen_64bit is not None and vlg_ecuc.is_file():
        tree = etree.parse(str(vlg_ecuc), parser)
        root = tree.getroot()
        ns = _ar_ns(root)
        val_text = "true" if case.vlinkgen_64bit else "false"
        for p in root.xpath(".//*[local-name()='ECUC-NUMERICAL-PARAM-VALUE']"):
            pd = p.find(_tag(ns, "DEFINITION-REF"))
            pv = p.find(_tag(ns, "VALUE"))
            if pd is not None and pv is not None and (pd.text or "").strip().endswith("/vLinkGen64BitMemoryMode"):
                pv.text = val_text
        tree.write(str(vlg_ecuc), encoding="utf-8", xml_declaration=True, pretty_print=True)


def _rewrite_dpa_sip(dpa_path: Path, sip_dir: Path) -> None:
    text = dpa_path.read_text(encoding="utf-8")
    sip_str = str(sip_dir.resolve())
    updated = re.sub(r"<SIP>.*?</SIP>", lambda _: f"<SIP>{sip_str}</SIP>", text)
    dpa_path.write_text(updated, encoding="utf-8")


def _copy_sample_project(sample_dir: Path, dst_dir: Path, sip_dir: Path) -> Path:
    """Copy minimal files from StartApplication into dst_dir (never mutating sample_dir)."""
    def _ignore(_src: str, names: List[str]) -> List[str]:
        return [n for n in names if n in ("obj", "lst", "_Canoe", "Canoe", "Log")]

    shutil.copytree(sample_dir, dst_dir, ignore=_ignore)
    dpa_files = list(dst_dir.glob("*.dpa"))
    if not dpa_files:
        raise FileNotFoundError(f"No .dpa file found in copied sample {dst_dir}")
    _rewrite_dpa_sip(dpa_files[0], sip_dir)
    return dpa_files[0]


def _vbrs_pre_has_collision(sip_dir: Path) -> bool:
    """Detect colliding `<SHORT-NAME>` (missing `_Pre`/`_Rec` suffix) in vBaseEnv BSWMD preconfigs."""
    bswmd_dir = sip_dir / "DemoComponents" / "vBaseEnv" / "BSWMD"
    if not bswmd_dir.is_dir():
        return False
    for arxml in bswmd_dir.rglob("*.arxml"):
        text = arxml.read_text(encoding="utf-8", errors="replace")
        for short_name in re.findall(
            r"<ECUC-MODULE-CONFIGURATION-VALUES\b[^>]*>\s*<SHORT-NAME>([^<]+)</SHORT-NAME>",
            text,
            re.DOTALL,
        ):
            if not short_name.endswith(("_Pre", "_Rec", "_pre", "_rec")):
                return True
    return False


def _sanitize_vbaseenv_preconfig_copy(arxml_path: Path) -> None:
    """Fix colliding `<SHORT-NAME>` inside a temp copy of a vBaseEnv preconfig file."""
    raw = arxml_path.read_text(encoding="utf-8")
    pattern = re.compile(
        r"(<ECUC-MODULE-CONFIGURATION-VALUES\b[^>]*>\s*<SHORT-NAME>)([^<]+)(</SHORT-NAME>)",
        re.DOTALL,
    )
    matches = list(pattern.finditer(raw))
    if not matches:
        return

    # Count how many bare (non-_Pre/_Rec) blocks appear for each module short-name
    bare_indices: Dict[str, List[int]] = {}
    for idx, m in enumerate(matches):
        sn = m.group(2)
        if not sn.endswith(("_Pre", "_Rec", "_pre", "_rec")):
            bare_indices.setdefault(sn, []).append(idx)
    if not bare_indices:
        return

    # In Vector's vBRS_THA6_pre.arxml, two colliding 'vBRS' blocks appear: the first holds
    # recommended clock/compiler defaults (_Rec) and the second holds preconfigured EvalBoardInfo (_Pre).
    # In single-block files (vBaseEnv_THA6_pre.arxml, vBRS_General_pre.arxml), the bare block is _Pre.
    replacements: Dict[int, str] = {}
    for sn, idx_list in bare_indices.items():
        if len(idx_list) == 2:
            replacements[idx_list[0]] = f"{sn}_Rec"
            replacements[idx_list[1]] = f"{sn}_Pre"
        else:
            for pos, match_idx in enumerate(idx_list):
                suffix = "_Pre" if pos == 0 else f"_Pre{pos}"
                replacements[match_idx] = f"{sn}{suffix}"

    out_parts: List[str] = []
    last = 0
    for idx, m in enumerate(matches):
        out_parts.append(raw[last:m.start()])
        if idx in replacements:
            out_parts.append(f"{m.group(1)}{replacements[idx]}{m.group(3)}")
        else:
            out_parts.append(m.group(0))
        last = m.end()
    out_parts.append(raw[last:])
    arxml_path.write_text("".join(out_parts), encoding="utf-8")


def _try_create_junction(link_path: Path, target_path: Path) -> bool:
    """Try creating a directory junction/symlink; return False if disallowed (e.g. sandbox)."""
    if os.name == "nt":
        res = subprocess.run(
            ["cmd", "/c", "mklink", "/J", str(link_path), str(target_path)],
            capture_output=True,
            text=True,
        )
        return res.returncode == 0
    try:
        os.symlink(target_path, link_path, target_is_directory=True)
        return True
    except OSError:
        return False


def _copy_minimal_sip_tree(sip_dir: Path, shadow_root: Path) -> None:
    """Copy only the BSWMD/GeneratorMsr/license metadata needed by DVCfgCmd when junctions are unavailable."""
    # 1. Components: copy BSWMD, GeneratorMsr (and .lic/.xml metadata), skip Implementation/Doc
    comp_src = sip_dir / "Components"
    if comp_src.is_dir():
        for mod_dir in comp_src.iterdir():
            if not mod_dir.is_dir():
                continue
            for item in mod_dir.iterdir():
                if item.is_dir() and item.name in ("BSWMD", "GeneratorMsr", "Generators", "Generator"):
                    shutil.copytree(item, shadow_root / "Components" / mod_dir.name / item.name)
                elif item.is_file() and item.suffix.lower() in (".lic", ".xml", ".arxml", ".properties"):
                    dst = shadow_root / "Components" / mod_dir.name / item.name
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(item, dst)

    # 2. ThirdParty: copy BSWMD/arxml/xml/properties metadata (skipping huge static sources/jars)
    tp_src = sip_dir / "ThirdParty"
    if tp_src.is_dir():
        for f in tp_src.rglob("*"):
            if not f.is_file():
                continue
            if f.suffix.lower() in (".arxml", ".xml", ".lic", ".properties"):
                rel = f.relative_to(sip_dir)
                dst = shadow_root / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, dst)

    # 3. Misc/SipModificationChecker & MakeSupport metadata
    for rel_sub in ("Misc/SipModificationChecker", "MakeSupport"):
        src_sub = sip_dir / rel_sub
        if src_sub.is_dir():
            for f in src_sub.rglob("*"):
                if f.is_file() and f.suffix.lower() in (".xml", ".arxml", ".lic", ".properties", ".mak"):
                    rel = f.relative_to(sip_dir)
                    dst = shadow_root / rel
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(f, dst)


def _remove_junctions(junctions: List[Path]) -> None:
    """Safely unlink directory junctions/symlinks without touching targets."""
    for link in reversed(junctions):
        try:
            if link.exists() or link.is_symlink():
                if os.name == "nt":
                    os.rmdir(link)
                else:
                    link.unlink()
        except OSError as exc:
            print(f"[vbrs_reference] warning: failed to remove junction {link}: {exc}", flush=True)


def _build_sip_shadow(sip_dir: Path, shadow_root: Path) -> tuple[Path, Path, List[Path]]:
    """Build a read-only shadow of SIP that fixes vBaseEnv preconfig collisions in temp.

    Returns ``(shadow_sip_dir, shadow_dvcfgcmd_path, junctions_to_cleanup)``.
    `DVCfgCmd.exe` resolves the BSW package root relative to its own install directory, so
    `DaVinciConfigurator` must reside inside `shadow_root` (copied without Documentation).
    """
    shadow_root.mkdir(parents=True, exist_ok=True)
    junctions: List[Path] = []
    try:
        # Always place DaVinciConfigurator inside shadow_root so DVCfgCmd uses shadow_root as SIP
        shutil.copytree(
            sip_dir / "DaVinciConfigurator",
            shadow_root / "DaVinciConfigurator",
            ignore=shutil.ignore_patterns("Documentation", "DVCfgCmd.log"),
        )
        shadow_dvcfgcmd = shadow_root / "DaVinciConfigurator" / "Core" / "DVCfgCmd.exe"

        # Probe junction capability on a lightweight SIP subdir
        probe_src = sip_dir / "DemoComponents" / "vBRS"
        probe_dst = shadow_root / "_probe_junction"
        use_junctions = probe_src.is_dir() and _try_create_junction(probe_dst, probe_src)
        if use_junctions:
            _remove_junctions([probe_dst])

        if use_junctions:
            for entry in sip_dir.iterdir():
                if not entry.is_dir() or entry.name.startswith("."):
                    continue
                if entry.name in ("DaVinciConfigurator", "DemoComponents", "Applications", "Doc"):
                    continue
                dst = shadow_root / entry.name
                if not _try_create_junction(dst, entry):
                    raise RuntimeError(f"Failed to create directory junction {dst} -> {entry}")
                junctions.append(dst)
        else:
            _copy_minimal_sip_tree(sip_dir, shadow_root)

        demo_src = sip_dir / "DemoComponents"
        demo_dst = shadow_root / "DemoComponents"
        demo_dst.mkdir(parents=True, exist_ok=True)
        for entry in demo_src.iterdir():
            if not entry.is_dir():
                continue
            if entry.name == "vBaseEnv":
                continue
            dst = demo_dst / entry.name
            if use_junctions:
                if not _try_create_junction(dst, entry):
                    raise RuntimeError(f"Failed to create directory junction {dst} -> {entry}")
                junctions.append(dst)
            else:
                shutil.copytree(entry, dst)

        vbe_src = demo_src / "vBaseEnv"
        vbe_dst = demo_dst / "vBaseEnv"
        vbe_dst.mkdir(parents=True, exist_ok=True)
        for entry in vbe_src.iterdir():
            if not entry.is_dir():
                continue
            if entry.name == "BSWMD":
                continue
            dst = vbe_dst / entry.name
            if use_junctions:
                if not _try_create_junction(dst, entry):
                    raise RuntimeError(f"Failed to create directory junction {dst} -> {entry}")
                junctions.append(dst)
            else:
                shutil.copytree(entry, dst)

        # Copy BSWMD tree and sanitize any colliding preconfig ShortNames in the temp copy
        bswmd_dst = vbe_dst / "BSWMD"
        shutil.copytree(vbe_src / "BSWMD", bswmd_dst)
        for arxml in bswmd_dst.rglob("*.arxml"):
            _sanitize_vbaseenv_preconfig_copy(arxml)

        return shadow_root, shadow_dvcfgcmd, junctions
    except Exception:
        _remove_junctions(junctions)
        raise


def generate_case(
    case: MatrixCase,
    *,
    dvcfgcmd: Path,
    sip_dir: Path,
    sample_dir: Path,
    fixture_root: Path,
    effective_sip_dir: Optional[Path] = None,
    shared_cfg_dir: Optional[Path] = None,
) -> Path:
    """Run DVCfgCmd on an isolated temp copy for one case and write stripped fixtures."""
    with tempfile.TemporaryDirectory(prefix=f"vbrs_ref_{case.name}_") as tmp_str:
        tmp_dir = Path(tmp_str)
        proj_copy = tmp_dir / "StartApplication"
        cfg_dir = shared_cfg_dir or (tmp_dir / "dvcfg_conf")
        cfg_dir.mkdir(parents=True, exist_ok=True)
        log_file = tmp_dir / "dvcfg.log"

        local_junctions: List[Path] = []
        try:
            dvcfg_to_use = dvcfgcmd
            if effective_sip_dir is not None:
                sip_to_use = effective_sip_dir
            elif _vbrs_pre_has_collision(sip_dir):
                sip_to_use, dvcfg_to_use, local_junctions = _build_sip_shadow(
                    sip_dir, tmp_dir / "sip_shadow"
                )
            else:
                sip_to_use = sip_dir

            dpa_path = _copy_sample_project(sample_dir, proj_copy, sip_to_use)
            ecuc_path = proj_copy / "Config" / "ECUC" / "StartApplication_vBRS_vBRS_ecuc.arxml"
            if not ecuc_path.is_file():
                raise FileNotFoundError(f"vBRS ECUC file missing in sample copy: {ecuc_path}")

            apply_case_to_vbrs_ecuc(ecuc_path, case)
            apply_companion_mutations(proj_copy, case)

            # Clean previously copied outputs so we only read freshly generated files
            appl_dir = proj_copy / "Appl"
            for rel_src, _ in OUTPUT_FILES:
                stale = appl_dir / rel_src
                if stale.exists():
                    stale.unlink()

            ws_dir = cfg_dir.parent / "osgi_ws"
            user_area_dir = cfg_dir.parent / "osgi_user"
            ws_dir.mkdir(parents=True, exist_ok=True)
            user_area_dir.mkdir(parents=True, exist_ok=True)
            cmd = [
                str(dvcfg_to_use),
                "-configuration",
                str(cfg_dir),
                "-data",
                str(ws_dir),
                "-user",
                str(user_area_dir),
                "-logFile",
                str(log_file),
                "-p",
                str(dpa_path),
                "-g",
                "-m",
                "/MICROSAR/vBRS",
                "--extGenStepsToGenerate",
                "",
            ]
            # Isolate APPDATA/LOCALAPPDATA/USERPROFILE inside temp so DaVinci's
            # USER_AND_PC PreferenceStore is writable and never pollutes the host profile.
            env = os.environ.copy()
            appdata_dir = cfg_dir.parent / "appdata"
            localappdata_dir = cfg_dir.parent / "localappdata"
            userhome_dir = cfg_dir.parent / "userhome"
            for d in (appdata_dir, localappdata_dir, userhome_dir):
                d.mkdir(parents=True, exist_ok=True)
            env["APPDATA"] = str(appdata_dir)
            env["LOCALAPPDATA"] = str(localappdata_dir)
            env["USERPROFILE"] = str(userhome_dir)
            res = subprocess.run(cmd, capture_output=True, text=True, cwd=str(tmp_dir), env=env)
            if res.returncode != 0:
                raise RuntimeError(
                    f"DVCfgCmd failed for case '{case.name}' (rc={res.returncode}):\n"
                    f"STDOUT:\n{res.stdout[-2000:]}\nSTDERR:\n{res.stderr[-1500:]}"
                )

            out_dir = fixture_root / case.name
            out_dir.mkdir(parents=True, exist_ok=True)
            written: List[str] = []
            for rel_src, out_name in OUTPUT_FILES:
                src_file = appl_dir / rel_src
                if not src_file.is_file():
                    continue
                body = strip_file_header(src_file.read_text(encoding="utf-8", errors="replace"), out_name)
                (out_dir / out_name).write_text(body, encoding="utf-8", newline="\n")
                written.append(out_name)

            meta = {
                "name": case.name,
                "description": case.description,
                "params": case.params,
                "refs": case.refs,
                "os_cores": [0] if case.os_single_core else [0, 1],
                "os_use_case": case.os_use_case or "STANDARD",
                "files": written,
            }
            (out_dir / "case.json").write_text(
                json.dumps(meta, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
                newline="\n",
            )
            # Also store the exact mutated vBRS ECUC (pure config, no Vector copyright text)
            shutil.copy2(ecuc_path, out_dir / "vBRS_ecuc.arxml")
            return out_dir
        finally:
            _remove_junctions(local_junctions)


def _resolve_paths(args: argparse.Namespace) -> tuple[Path, Path, Path]:
    sip_raw = args.sip or os.environ.get("DAVINCI_SIP_DIR", "")
    if not sip_raw:
        raise SystemExit("Set DAVINCI_SIP_DIR or pass --sip (e.g. D:\\davinci\\mcuapp)")
    sip_dir = Path(sip_raw)
    dvcfg_raw = args.dvcfgcmd or os.environ.get("DAVINCI_DVCFGCMD") or str(
        sip_dir / "DaVinciConfigurator" / "Core" / "DVCfgCmd.exe"
    )
    sample_raw = args.sample or os.environ.get("DAVINCI_STARTAPP_DIR") or str(
        sip_dir / "Applications" / "SipAddon" / "StartApplication"
    )
    dvcfgcmd = Path(dvcfg_raw)
    sample_dir = Path(sample_raw)
    for label, p in (("SIP", sip_dir), ("DVCfgCmd", dvcfgcmd), ("StartApplication", sample_dir)):
        if not p.exists():
            raise SystemExit(f"{label} path does not exist: {p}")
    return dvcfgcmd, sip_dir, sample_dir


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Generate DaVinci vBRS reference fixtures")
    parser.add_argument("--sip", help="Path to Vector SIP root (or set DAVINCI_SIP_DIR)")
    parser.add_argument("--dvcfgcmd", help="Path to DVCfgCmd.exe (or set DAVINCI_DVCFGCMD)")
    parser.add_argument("--sample", help="Path to StartApplication sample (or set DAVINCI_STARTAPP_DIR)")
    parser.add_argument("--out", default=str(DEFAULT_FIXTURE_ROOT), help="Output fixture directory")
    parser.add_argument("--case", action="append", help="Specific case name(s) to generate (default: all)")
    parser.add_argument("--continue-on-error", action="store_true", help="Continue generating remaining cases after a failure")
    args = parser.parse_args(argv)

    dvcfgcmd, sip_dir, sample_dir = _resolve_paths(args)
    fixture_root = Path(args.out)

    selected = MATRIX_CASES
    if args.case:
        wanted = set(args.case)
        selected = [c for c in MATRIX_CASES if c.name in wanted]
        missing = wanted - {c.name for c in selected}
        if missing:
            raise SystemExit(f"Unknown case(s): {', '.join(sorted(missing))}")

    with tempfile.TemporaryDirectory(prefix="vbrs_ref_shared_") as shared_tmp:
        shared_dir = Path(shared_tmp)
        shared_cfg_dir = shared_dir / "dvcfg_conf"
        shared_cfg_dir.mkdir(parents=True, exist_ok=True)
        junctions: List[Path] = []
        try:
            if _vbrs_pre_has_collision(sip_dir):
                effective_sip, effective_dvcfgcmd, junctions = _build_sip_shadow(
                    sip_dir, shared_dir / "sip_shadow"
                )
            else:
                effective_sip = sip_dir
                effective_dvcfgcmd = dvcfgcmd

            failures: List[str] = []
            for case in selected:
                print(f"[vbrs_reference] Generating case '{case.name}'...", flush=True)
                try:
                    out_dir = generate_case(
                        case,
                        dvcfgcmd=effective_dvcfgcmd,
                        sip_dir=sip_dir,
                        sample_dir=sample_dir,
                        fixture_root=fixture_root,
                        effective_sip_dir=effective_sip,
                        shared_cfg_dir=shared_cfg_dir,
                    )
                    print(f"[vbrs_reference] Wrote fixtures to {out_dir}", flush=True)
                except Exception as exc:
                    if not args.continue_on_error:
                        raise
                    print(f"[vbrs_reference] FAILED case '{case.name}': {exc}", flush=True)
                    failures.append(case.name)
        finally:
            _remove_junctions(junctions)
    if failures:
        print(f"[vbrs_reference] Completed with {len(failures)} failure(s): {', '.join(failures)}", flush=True)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
