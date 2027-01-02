"""Regression and C99 compilation tests for the 4 DaVinci RTE parity fixes."""

from pathlib import Path
import shutil
import subprocess
from textwrap import dedent

import pytest

from autosar_configurator.core.model.configuration_model import EcucContainerValue
from autosar_configurator.core.parser.ecuc_def_parser import EcucDefParser
from autosar_configurator.core.workspace_manager import ModuleEntry, WorkspaceManager
from autosar_configurator.generator.platform_gen import (
    _rte_partition_sections,
    generate_platform_artifacts,
)
from autosar_configurator.generator.rte import (
    BswIbIndex,
    RteModelExtractor,
    RteSchMGenerator,
)
from autosar_configurator.ui.controllers.generation_controller import (
    _supplement_memmap_headers,
)
from tests.generator.test_rte_phase2_phase3 import _minimal_module_def_arxml


def _c(parent, name: str, dref: str, *, refs=None, params=None) -> EcucContainerValue:
    """Local helper: build a container instance under ``parent`` (module config or container)."""
    c = EcucContainerValue(
        short_name=name,
        definition_ref=dref,
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    if hasattr(parent, "add_container"):
        parent.add_container(c)
    else:
        parent.add_sub_container(c)
    for pname, pval in (params or {}).items():
        pdt, pv = (pval[0], pval[1]) if isinstance(pval, tuple) else ("BOOLEAN", pval)
        c.set_parameter_value(pname, pv, f"{dref}/{pname}")
        c.parameter_values[pname].dest_type = {
            "INTEGER": "ECUC-INTEGER-PARAM-DEF",
            "ENUMERATION": "ECUC-ENUMERATION-PARAM-DEF",
            "BOOLEAN": "ECUC-BOOLEAN-PARAM-DEF",
            "FLOAT": "ECUC-FLOAT-PARAM-DEF",
        }.get(pdt, "ECUC-BOOLEAN-PARAM-DEF")
    for rname, rref in (refs or {}).items():
        c.set_reference_value(rname, rref, f"{dref}/{rname}", dest_type="ECUC-FOREIGN-REFERENCE-DEF")
    return c


def _p(c: EcucContainerValue, name: str, val, dt: str = "ECUC-BOOLEAN-PARAM-DEF"):
    c.set_parameter_value(name, val, f"{c.definition_ref}/{name}")
    c.parameter_values[name].dest_type = dt


def _r(c: EcucContainerValue, name: str, ref: str, *, dt: str = "ECUC-REFERENCE-DEF", vdest: str = "ECUC-CONTAINER-VALUE"):
    c.set_reference_value(name, ref, f"{c.definition_ref}/{name}", dest_type=dt, value_ref_dest=vdest)


def _mr(c: EcucContainerValue, name: str, refs):
    for idx, ref in enumerate(refs):
        c.add_multi_reference_value(name, ref, f"{c.definition_ref}/{name}", idx)


def _write_c99_stubs(stub_dir: Path, *, memmap_extra: str = "") -> None:
    stub_dir.mkdir(parents=True, exist_ok=True)
    (stub_dir / "Platform_Types.h").write_text(
        dedent("""\
            #ifndef PLATFORM_TYPES_H
            #define PLATFORM_TYPES_H
            typedef unsigned char boolean;
            typedef unsigned char uint8;
            typedef unsigned short uint16;
            typedef unsigned int uint32;
            typedef unsigned long long uint64;
            typedef signed char sint8;
            typedef signed short sint16;
            typedef signed int sint32;
            typedef signed long long sint64;
            typedef float float32;
            typedef double float64;
            #ifndef TRUE
            # define TRUE ((boolean)1U)
            #endif
            #ifndef FALSE
            # define FALSE ((boolean)0U)
            #endif
            #endif
        """),
        encoding="utf-8",
    )
    (stub_dir / "Compiler.h").write_text(
        dedent("""\
            #ifndef COMPILER_H
            #define COMPILER_H
            #define AUTOMATIC
            #define STATIC static
            #define FUNC(rettype, memclass) rettype
            #define VAR(vartype, memclass) vartype
            #define P2VAR(ptrtype, memclass, ptrclass) ptrtype *
            #define P2CONST(ptrtype, memclass, ptrclass) const ptrtype *
            #define CONST(ctype, memclass) const ctype
            #define CONSTP2CONST(ptrtype, memclass, ptrclass) const ptrtype * const
            #endif
        """),
        encoding="utf-8",
    )
    (stub_dir / "Std_Types.h").write_text(
        dedent("""\
            #ifndef STD_TYPES_H
            #define STD_TYPES_H
            #include "Platform_Types.h"
            #include "Compiler.h"
            typedef uint8 Std_ReturnType;
            #ifndef E_OK
            # define E_OK ((Std_ReturnType)0U)
            #endif
            #ifndef E_NOT_OK
            # define E_NOT_OK ((Std_ReturnType)1U)
            #endif
            #ifndef NULL_PTR
            # define NULL_PTR ((void *)0)
            #endif
            #endif
        """),
        encoding="utf-8",
    )
    (stub_dir / "MemMap.h").write_text(memmap_extra or "/* stub MemMap */\n", encoding="utf-8")
    (stub_dir / "Os.h").write_text(
        dedent("""\
            #ifndef OS_H
            #define OS_H
            #include "Std_Types.h"
            typedef uint32 TickType;
            typedef TickType *TickRefType;
            typedef uint32 EventMaskType;
            typedef uint8 TaskType;
            typedef uint8 AlarmType;
            typedef uint8 CounterType;
            #define TASK(name) void OsTaskFn_##name(void)
            #define OsTask_Main ((TaskType)0U)
            static inline void SuspendAllInterrupts(void) {}
            static inline void ResumeAllInterrupts(void) {}
            static inline void SuspendOSInterrupts(void) {}
            static inline void ResumeOSInterrupts(void) {}
            static inline uint8 GetCoreID(void) { return 0U; }
            static inline void ShutdownOS(uint8 err) { (void)err; }
            #endif
        """),
        encoding="utf-8",
    )


def _compile_c99(src: Path, include_dirs: list[Path]) -> None:
    clang = shutil.which("clang") or shutil.which("cc")
    if clang is None:
        pytest.skip("clang/cc unavailable")
    cmd = [clang, "-std=c99", "-Wall", "-Wextra", "-Werror", "-fsyntax-only"]
    for inc in include_dirs:
        cmd.extend(["-I", str(inc)])
    cmd.append(str(src))
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    assert proc.returncode == 0, f"C99 check failed for {src.name}:\n{proc.stderr}\n{proc.stdout}"


def _build_base_rte_project(tmp_path: Path, arxml_files: dict[str, str], extra_modules: tuple[str, ...] = ()):
    proj_dir = tmp_path / "proj"
    ws = WorkspaceManager()
    project = ws.create_project("ParityProj", proj_dir)
    bswmd_dir = tmp_path / "bswmds"
    bswmd_dir.mkdir(parents=True, exist_ok=True)

    def _add_mod(name: str):
        p = bswmd_dir / f"{name}_bswmd.arxml"
        p.write_bytes(_minimal_module_def_arxml(name, pkg_prefix="MICROSAR"))
        module_def = EcucDefParser().parse_module_def_file(p)
        assert module_def is not None, f"failed to parse {name} bswmd"
        return project.add_module(module_def, p)

    # Os
    os_mgr = _add_mod("Os")
    os_cfg = os_mgr.configuration
    _c(os_cfg, "OsCore0", "/MICROSAR/Os/OsCore")
    app0 = _c(os_cfg, "SystemApplication_OsCore0", "/MICROSAR/Os/OsApplication")
    _r(app0, "OsAppTaskRef", "/ActiveEcuC/Os/OsTask_Main")
    t0 = _c(os_cfg, "OsTask_Main", "/MICROSAR/Os/OsTask")
    _p(t0, "OsTaskPriority", 10, "ECUC-INTEGER-PARAM-DEF")
    _p(t0, "OsTaskType", "BASIC", "ECUC-ENUMERATION-PARAM-DEF")

    # Rte
    rte_mgr = _add_mod("Rte")
    rte_cfg = rte_mgr.configuration
    gen = _c(rte_cfg, "RteGeneration", "/MICROSAR/Rte/RteGeneration")
    _p(gen, "RteVfbTraceEnabled", False, "ECUC-BOOLEAN-PARAM-DEF")
    for mod in extra_modules:
        _add_mod(mod)
        if mod in ("Can", "Dio", "Mcu"):
            continue
        bsw = _c(rte_cfg, mod, "/MICROSAR/Rte/RteBswModuleInstance")
        _r(bsw, "RteBswModuleConfigurationRef", f"/ActiveEcuC/{mod}", dt="ECUC-FOREIGN-REFERENCE-DEF")

    for rel, xml in arxml_files.items():
        dst = proj_dir / "system" / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(dedent(xml), encoding="utf-8")

    return project, proj_dir


def test_fix1_union_typedef_and_external_type_emitter_filtering(tmp_path: Path):
    project, proj_dir = _build_base_rte_project(
        tmp_path,
        {
            "Developer/DataTypes.arxml": """\
                <?xml version="1.0" encoding="UTF-8"?>
                <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
                  <AR-PACKAGES>
                    <AR-PACKAGE>
                      <SHORT-NAME>AUTOSAR_Platform</SHORT-NAME>
                      <AR-PACKAGES>
                        <AR-PACKAGE>
                          <SHORT-NAME>BaseTypes</SHORT-NAME>
                          <ELEMENTS>
                            <SW-BASE-TYPE><SHORT-NAME>uint32</SHORT-NAME><NATIVE-DECLARATION>uint32</NATIVE-DECLARATION></SW-BASE-TYPE>
                            <SW-BASE-TYPE><SHORT-NAME>uint8</SHORT-NAME><NATIVE-DECLARATION>uint8</NATIVE-DECLARATION></SW-BASE-TYPE>
                          </ELEMENTS>
                        </AR-PACKAGE>
                        <AR-PACKAGE>
                          <SHORT-NAME>ImplementationDataTypes</SHORT-NAME>
                          <ELEMENTS>
                            <IMPLEMENTATION-DATA-TYPE>
                              <SHORT-NAME>uint32</SHORT-NAME><CATEGORY>VALUE</CATEGORY>
                              <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                                <BASE-TYPE-REF DEST="SW-BASE-TYPE">/AUTOSAR_Platform/BaseTypes/uint32</BASE-TYPE-REF>
                              </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                              <TYPE-EMITTER>Platform_Types.h</TYPE-EMITTER>
                            </IMPLEMENTATION-DATA-TYPE>
                            <IMPLEMENTATION-DATA-TYPE>
                              <SHORT-NAME>uint8</SHORT-NAME><CATEGORY>VALUE</CATEGORY>
                              <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                                <BASE-TYPE-REF DEST="SW-BASE-TYPE">/AUTOSAR_Platform/BaseTypes/uint8</BASE-TYPE-REF>
                              </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                              <TYPE-EMITTER>Platform_Types.h</TYPE-EMITTER>
                            </IMPLEMENTATION-DATA-TYPE>
                          </ELEMENTS>
                        </AR-PACKAGE>
                      </AR-PACKAGES>
                    </AR-PACKAGE>
                    <AR-PACKAGE>
                      <SHORT-NAME>DataTypes</SHORT-NAME>
                      <ELEMENTS>
                        <IMPLEMENTATION-DATA-TYPE>
                          <SHORT-NAME>SC0_GENERERR</SHORT-NAME>
                          <CATEGORY>UNION</CATEGORY>
                          <SUB-ELEMENTS>
                            <IMPLEMENTATION-DATA-TYPE-ELEMENT>
                              <SHORT-NAME>U</SHORT-NAME><CATEGORY>TYPE_REFERENCE</CATEGORY>
                              <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                                <IMPLEMENTATION-DATA-TYPE-REF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint32</IMPLEMENTATION-DATA-TYPE-REF>
                              </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                            </IMPLEMENTATION-DATA-TYPE-ELEMENT>
                            <IMPLEMENTATION-DATA-TYPE-ELEMENT>
                              <SHORT-NAME>B_Byte</SHORT-NAME><CATEGORY>TYPE_REFERENCE</CATEGORY>
                              <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                                <IMPLEMENTATION-DATA-TYPE-REF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint8</IMPLEMENTATION-DATA-TYPE-REF>
                              </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                            </IMPLEMENTATION-DATA-TYPE-ELEMENT>
                          </SUB-ELEMENTS>
                          <TYPE-EMITTER>RTE</TYPE-EMITTER>
                        </IMPLEMENTATION-DATA-TYPE>
                      </ELEMENTS>
                    </AR-PACKAGE>
                  </AR-PACKAGES>
                </AUTOSAR>
            """,
            "ServiceComponents/Os_swc.arxml": """\
                <?xml version="1.0" encoding="UTF-8"?>
                <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
                  <AR-PACKAGES>
                    <AR-PACKAGE>
                      <SHORT-NAME>MICROSAR</SHORT-NAME>
                      <AR-PACKAGES>
                        <AR-PACKAGE>
                          <SHORT-NAME>Os_swc</SHORT-NAME>
                          <ELEMENTS>
                            <IMPLEMENTATION-DATA-TYPE>
                              <SHORT-NAME>CounterType</SHORT-NAME>
                              <CATEGORY>TYPE_REFERENCE</CATEGORY>
                              <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                                <IMPLEMENTATION-DATA-TYPE-REF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint8</IMPLEMENTATION-DATA-TYPE-REF>
                              </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                              <TYPE-EMITTER>Os</TYPE-EMITTER>
                            </IMPLEMENTATION-DATA-TYPE>
                            <IMPLEMENTATION-DATA-TYPE>
                              <SHORT-NAME>NetworkHandleType</SHORT-NAME>
                              <CATEGORY>TYPE_REFERENCE</CATEGORY>
                              <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                                <IMPLEMENTATION-DATA-TYPE-REF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint8</IMPLEMENTATION-DATA-TYPE-REF>
                              </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                              <TYPE-EMITTER>ComM</TYPE-EMITTER>
                            </IMPLEMENTATION-DATA-TYPE>
                          </ELEMENTS>
                        </AR-PACKAGE>
                      </AR-PACKAGES>
                    </AR-PACKAGE>
                  </AR-PACKAGES>
                </AUTOSAR>
            """,
        },
    )

    out_dir = tmp_path / "gen"
    gen = RteSchMGenerator(project, include_phase2_3=True)
    report = gen.generate(out_dir, flat=False)
    assert report.ok, report.errors

    rte_type_h = (out_dir / "Rte/include/Rte_Type.h").read_text(encoding="utf-8")
    assert "typedef union" in rte_type_h
    assert "uint32 U;" in rte_type_h
    assert "uint8 B_Byte;" in rte_type_h
    assert "} SC0_GENERERR;" in rte_type_h
    assert "CounterType;" not in rte_type_h
    assert "NetworkHandleType;" not in rte_type_h

    stubs = tmp_path / "stubs"
    _write_c99_stubs(stubs)
    check_c = tmp_path / "check_union.c"
    check_c.write_text(
        dedent("""\
            #include "Os.h"
            #include "Rte_Type.h"
            SC0_GENERERR g_err = { 0U };
            CounterType g_cnt = 0U;
        """),
        encoding="utf-8",
    )
    generate_platform_artifacts(project, out_dir, flat=False, include_memmap=True, include_comstack=False, include_vbrs=False, compiler="host")
    _compile_c99(check_c, [stubs, out_dir / "Rte/include", out_dir / "MemMap/include"])


def test_fix2_cs_errors_adt_limits_included_types_mappings_and_mode_macros(tmp_path: Path):
    project, _proj_dir = _build_base_rte_project(
        tmp_path,
        {
            "Developer/SwcModel.arxml": """\
                <?xml version="1.0" encoding="UTF-8"?>
                <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
                  <AR-PACKAGES>
                    <AR-PACKAGE>
                      <SHORT-NAME>AUTOSAR_Platform</SHORT-NAME>
                      <AR-PACKAGES>
                        <AR-PACKAGE>
                          <SHORT-NAME>BaseTypes</SHORT-NAME>
                          <ELEMENTS>
                            <SW-BASE-TYPE><SHORT-NAME>uint8</SHORT-NAME><NATIVE-DECLARATION>uint8</NATIVE-DECLARATION></SW-BASE-TYPE>
                            <SW-BASE-TYPE><SHORT-NAME>uint16</SHORT-NAME><NATIVE-DECLARATION>uint16</NATIVE-DECLARATION></SW-BASE-TYPE>
                            <SW-BASE-TYPE><SHORT-NAME>sint16</SHORT-NAME><NATIVE-DECLARATION>sint16</NATIVE-DECLARATION></SW-BASE-TYPE>
                            <SW-BASE-TYPE><SHORT-NAME>float32</SHORT-NAME><NATIVE-DECLARATION>float32</NATIVE-DECLARATION></SW-BASE-TYPE>
                          </ELEMENTS>
                        </AR-PACKAGE>
                        <AR-PACKAGE>
                          <SHORT-NAME>ImplementationDataTypes</SHORT-NAME>
                          <ELEMENTS>
                            <IMPLEMENTATION-DATA-TYPE>
                              <SHORT-NAME>uint8</SHORT-NAME><CATEGORY>VALUE</CATEGORY>
                              <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                                <BASE-TYPE-REF DEST="SW-BASE-TYPE">/AUTOSAR_Platform/BaseTypes/uint8</BASE-TYPE-REF>
                              </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                            </IMPLEMENTATION-DATA-TYPE>
                            <IMPLEMENTATION-DATA-TYPE>
                              <SHORT-NAME>uint16</SHORT-NAME><CATEGORY>VALUE</CATEGORY>
                              <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                                <BASE-TYPE-REF DEST="SW-BASE-TYPE">/AUTOSAR_Platform/BaseTypes/uint16</BASE-TYPE-REF>
                              </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                            </IMPLEMENTATION-DATA-TYPE>
                            <IMPLEMENTATION-DATA-TYPE>
                              <SHORT-NAME>sint16</SHORT-NAME><CATEGORY>VALUE</CATEGORY>
                              <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                                <BASE-TYPE-REF DEST="SW-BASE-TYPE">/AUTOSAR_Platform/BaseTypes/sint16</BASE-TYPE-REF>
                              </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                            </IMPLEMENTATION-DATA-TYPE>
                            <IMPLEMENTATION-DATA-TYPE>
                              <SHORT-NAME>float32</SHORT-NAME><CATEGORY>VALUE</CATEGORY>
                              <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                                <BASE-TYPE-REF DEST="SW-BASE-TYPE">/AUTOSAR_Platform/BaseTypes/float32</BASE-TYPE-REF>
                              </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                            </IMPLEMENTATION-DATA-TYPE>
                          </ELEMENTS>
                        </AR-PACKAGE>
                      </AR-PACKAGES>
                    </AR-PACKAGE>
                    <AR-PACKAGE>
                      <SHORT-NAME>DataTypes</SHORT-NAME>
                      <ELEMENTS>
                        <DATA-CONSTR>
                          <SHORT-NAME>DC_AcCurrent</SHORT-NAME>
                          <DATA-CONSTR-RULES><DATA-CONSTR-RULE>
                            <PHYS-CONSTRS><LOWER-LIMIT>0</LOWER-LIMIT><UPPER-LIMIT>4000</UPPER-LIMIT></PHYS-CONSTRS>
                            <INTERNAL-CONSTRS><LOWER-LIMIT>2000</LOWER-LIMIT><UPPER-LIMIT>10000</UPPER-LIMIT></INTERNAL-CONSTRS>
                          </DATA-CONSTR-RULE></DATA-CONSTR-RULES>
                        </DATA-CONSTR>
                        <DATA-CONSTR>
                          <SHORT-NAME>DC_SignedTorque</SHORT-NAME>
                          <DATA-CONSTR-RULES><DATA-CONSTR-RULE>
                            <INTERNAL-CONSTRS><LOWER-LIMIT>-100</LOWER-LIMIT><UPPER-LIMIT>100</UPPER-LIMIT></INTERNAL-CONSTRS>
                          </DATA-CONSTR-RULE></DATA-CONSTR-RULES>
                        </DATA-CONSTR>
                        <DATA-CONSTR>
                          <SHORT-NAME>DC_FloatOpen</SHORT-NAME>
                          <DATA-CONSTR-RULES><DATA-CONSTR-RULE>
                            <INTERNAL-CONSTRS><LOWER-LIMIT>-INF</LOWER-LIMIT><UPPER-LIMIT>INF</UPPER-LIMIT></INTERNAL-CONSTRS>
                          </DATA-CONSTR-RULE></DATA-CONSTR-RULES>
                        </DATA-CONSTR>
                        <DATA-CONSTR>
                          <SHORT-NAME>DC_ImplOnly</SHORT-NAME>
                          <DATA-CONSTR-RULES><DATA-CONSTR-RULE>
                            <INTERNAL-CONSTRS><LOWER-LIMIT>1</LOWER-LIMIT><UPPER-LIMIT>9</UPPER-LIMIT></INTERNAL-CONSTRS>
                          </DATA-CONSTR-RULE></DATA-CONSTR-RULES>
                        </DATA-CONSTR>
                        <APPLICATION-PRIMITIVE-DATA-TYPE>
                          <SHORT-NAME>Sig_AcCurrent_adt</SHORT-NAME><CATEGORY>VALUE</CATEGORY>
                          <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                            <DATA-CONSTR-REF DEST="DATA-CONSTR">/DataTypes/DC_AcCurrent</DATA-CONSTR-REF>
                          </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                        </APPLICATION-PRIMITIVE-DATA-TYPE>
                        <APPLICATION-PRIMITIVE-DATA-TYPE>
                          <SHORT-NAME>Sig_SignedTrq_adt</SHORT-NAME><CATEGORY>VALUE</CATEGORY>
                          <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                            <DATA-CONSTR-REF DEST="DATA-CONSTR">/DataTypes/DC_SignedTorque</DATA-CONSTR-REF>
                          </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                        </APPLICATION-PRIMITIVE-DATA-TYPE>
                        <APPLICATION-PRIMITIVE-DATA-TYPE>
                          <SHORT-NAME>Sig_Float_adt</SHORT-NAME><CATEGORY>VALUE</CATEGORY>
                          <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                            <DATA-CONSTR-REF DEST="DATA-CONSTR">/DataTypes/DC_FloatOpen</DATA-CONSTR-REF>
                          </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                        </APPLICATION-PRIMITIVE-DATA-TYPE>
                        <IMPLEMENTATION-DATA-TYPE>
                          <SHORT-NAME>ImplBoundedType</SHORT-NAME><CATEGORY>TYPE_REFERENCE</CATEGORY>
                          <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                            <DATA-CONSTR-REF DEST="DATA-CONSTR">/DataTypes/DC_ImplOnly</DATA-CONSTR-REF>
                            <IMPLEMENTATION-DATA-TYPE-REF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint8</IMPLEMENTATION-DATA-TYPE-REF>
                          </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                        </IMPLEMENTATION-DATA-TYPE>
                        <COMPU-METHOD>
                          <SHORT-NAME>CM_DcmOpStatus</SHORT-NAME><CATEGORY>TEXTTABLE</CATEGORY>
                          <COMPU-INTERNAL-TO-PHYS><COMPU-SCALES>
                            <COMPU-SCALE><SHORT-LABEL>DCM_INITIAL</SHORT-LABEL><LOWER-LIMIT>0</LOWER-LIMIT><UPPER-LIMIT>0</UPPER-LIMIT><COMPU-CONST><VT>DCM_INITIAL</VT></COMPU-CONST></COMPU-SCALE>
                            <COMPU-SCALE><SHORT-LABEL>DCM_PENDING</SHORT-LABEL><LOWER-LIMIT>1</LOWER-LIMIT><UPPER-LIMIT>1</UPPER-LIMIT><COMPU-CONST><VT>DCM_PENDING</VT></COMPU-CONST></COMPU-SCALE>
                          </COMPU-SCALES></COMPU-INTERNAL-TO-PHYS>
                        </COMPU-METHOD>
                        <IMPLEMENTATION-DATA-TYPE>
                          <SHORT-NAME>Dcm_OpStatusType</SHORT-NAME><CATEGORY>TYPE_REFERENCE</CATEGORY>
                          <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                            <COMPU-METHOD-REF DEST="COMPU-METHOD">/DataTypes/CM_DcmOpStatus</COMPU-METHOD-REF>
                            <IMPLEMENTATION-DATA-TYPE-REF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint8</IMPLEMENTATION-DATA-TYPE-REF>
                          </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                        </IMPLEMENTATION-DATA-TYPE>
                        <IMPLEMENTATION-DATA-TYPE>
                          <SHORT-NAME>Dcm_DiagnosticSessionControlType</SHORT-NAME><CATEGORY>TYPE_REFERENCE</CATEGORY>
                          <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                            <IMPLEMENTATION-DATA-TYPE-REF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint8</IMPLEMENTATION-DATA-TYPE-REF>
                          </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                        </IMPLEMENTATION-DATA-TYPE>
                        <IMPLEMENTATION-DATA-TYPE>
                          <SHORT-NAME>ComMMode_ReferenceType</SHORT-NAME><CATEGORY>TYPE_REFERENCE</CATEGORY>
                          <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                            <IMPLEMENTATION-DATA-TYPE-REF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint8</IMPLEMENTATION-DATA-TYPE-REF>
                          </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                        </IMPLEMENTATION-DATA-TYPE>
                        <DATA-TYPE-MAPPING-SET>
                          <SHORT-NAME>DcmAndComMMappingSet</SHORT-NAME>
                          <DATA-TYPE-MAPS>
                            <DATA-TYPE-MAP>
                              <APPLICATION-DATA-TYPE-REF DEST="APPLICATION-PRIMITIVE-DATA-TYPE">/DataTypes/Sig_AcCurrent_adt</APPLICATION-DATA-TYPE-REF>
                              <IMPLEMENTATION-DATA-TYPE-REF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint16</IMPLEMENTATION-DATA-TYPE-REF>
                            </DATA-TYPE-MAP>
                            <DATA-TYPE-MAP>
                              <APPLICATION-DATA-TYPE-REF DEST="APPLICATION-PRIMITIVE-DATA-TYPE">/DataTypes/Sig_SignedTrq_adt</APPLICATION-DATA-TYPE-REF>
                              <IMPLEMENTATION-DATA-TYPE-REF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/sint16</IMPLEMENTATION-DATA-TYPE-REF>
                            </DATA-TYPE-MAP>
                            <DATA-TYPE-MAP>
                              <APPLICATION-DATA-TYPE-REF DEST="APPLICATION-PRIMITIVE-DATA-TYPE">/DataTypes/Sig_Float_adt</APPLICATION-DATA-TYPE-REF>
                              <IMPLEMENTATION-DATA-TYPE-REF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/float32</IMPLEMENTATION-DATA-TYPE-REF>
                            </DATA-TYPE-MAP>
                          </DATA-TYPE-MAPS>
                          <MODE-REQUEST-TYPE-MAPS>
                            <MODE-REQUEST-TYPE-MAP>
                              <IMPLEMENTATION-DATA-TYPE-REF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/Dcm_DiagnosticSessionControlType</IMPLEMENTATION-DATA-TYPE-REF>
                              <MODE-GROUP-REF DEST="MODE-DECLARATION-GROUP">/Modes/DcmDiagnosticSessionControl</MODE-GROUP-REF>
                            </MODE-REQUEST-TYPE-MAP>
                            <MODE-REQUEST-TYPE-MAP>
                              <IMPLEMENTATION-DATA-TYPE-REF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/ComMMode_ReferenceType</IMPLEMENTATION-DATA-TYPE-REF>
                              <MODE-GROUP-REF DEST="MODE-DECLARATION-GROUP">/Modes/ComMMode</MODE-GROUP-REF>
                            </MODE-REQUEST-TYPE-MAP>
                          </MODE-REQUEST-TYPE-MAPS>
                        </DATA-TYPE-MAPPING-SET>
                      </ELEMENTS>
                    </AR-PACKAGE>
                    <AR-PACKAGE>
                      <SHORT-NAME>Modes</SHORT-NAME>
                      <ELEMENTS>
                        <MODE-DECLARATION-GROUP>
                          <SHORT-NAME>DcmDiagnosticSessionControl</SHORT-NAME>
                          <INITIAL-MODE-REF DEST="MODE-DECLARATION">/Modes/DcmDiagnosticSessionControl/DEFAULT_SESSION</INITIAL-MODE-REF>
                          <MODE-DECLARATIONS>
                            <MODE-DECLARATION><SHORT-NAME>DEFAULT_SESSION</SHORT-NAME><VALUE>1</VALUE></MODE-DECLARATION>
                            <MODE-DECLARATION><SHORT-NAME>EXTENDED_SESSION</SHORT-NAME><VALUE>3</VALUE></MODE-DECLARATION>
                          </MODE-DECLARATIONS>
                          <ON-TRANSITION-VALUE>255</ON-TRANSITION-VALUE>
                        </MODE-DECLARATION-GROUP>
                        <MODE-DECLARATION-GROUP>
                          <SHORT-NAME>ComMMode</SHORT-NAME>
                          <INITIAL-MODE-REF DEST="MODE-DECLARATION">/Modes/ComMMode/COMM_NO_COMMUNICATION</INITIAL-MODE-REF>
                          <MODE-DECLARATIONS>
                            <MODE-DECLARATION><SHORT-NAME>COMM_NO_COMMUNICATION</SHORT-NAME><VALUE>0</VALUE></MODE-DECLARATION>
                            <MODE-DECLARATION><SHORT-NAME>COMM_FULL_COMMUNICATION</SHORT-NAME><VALUE>2</VALUE></MODE-DECLARATION>
                          </MODE-DECLARATIONS>
                        </MODE-DECLARATION-GROUP>
                      </ELEMENTS>
                    </AR-PACKAGE>
                    <AR-PACKAGE>
                      <SHORT-NAME>PortInterfaces</SHORT-NAME>
                      <ELEMENTS>
                        <SENDER-RECEIVER-INTERFACE>
                          <SHORT-NAME>SrMetrics</SHORT-NAME>
                          <DATA-ELEMENTS>
                            <VARIABLE-DATA-PROTOTYPE>
                              <SHORT-NAME>AcCurr</SHORT-NAME>
                              <TYPE-TREF DEST="APPLICATION-PRIMITIVE-DATA-TYPE">/DataTypes/Sig_AcCurrent_adt</TYPE-TREF>
                            </VARIABLE-DATA-PROTOTYPE>
                            <VARIABLE-DATA-PROTOTYPE>
                              <SHORT-NAME>Trq</SHORT-NAME>
                              <TYPE-TREF DEST="APPLICATION-PRIMITIVE-DATA-TYPE">/DataTypes/Sig_SignedTrq_adt</TYPE-TREF>
                            </VARIABLE-DATA-PROTOTYPE>
                            <VARIABLE-DATA-PROTOTYPE>
                              <SHORT-NAME>OpenFlt</SHORT-NAME>
                              <TYPE-TREF DEST="APPLICATION-PRIMITIVE-DATA-TYPE">/DataTypes/Sig_Float_adt</TYPE-TREF>
                            </VARIABLE-DATA-PROTOTYPE>
                            <VARIABLE-DATA-PROTOTYPE>
                              <SHORT-NAME>ImplRaw</SHORT-NAME>
                              <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/ImplBoundedType</TYPE-TREF>
                            </VARIABLE-DATA-PROTOTYPE>
                          </DATA-ELEMENTS>
                        </SENDER-RECEIVER-INTERFACE>
                        <CLIENT-SERVER-INTERFACE>
                          <SHORT-NAME>DCMServices</SHORT-NAME>
                          <IS-SERVICE>true</IS-SERVICE>
                          <OPERATIONS>
                            <CLIENT-SERVER-OPERATION>
                              <SHORT-NAME>GetSecurityAttemptCounter</SHORT-NAME>
                              <POSSIBLE-ERROR-REFS><POSSIBLE-ERROR-REF DEST="APPLICATION-ERROR">/PortInterfaces/DCMServices/E_NOT_OK</POSSIBLE-ERROR-REF></POSSIBLE-ERROR-REFS>
                            </CLIENT-SERVER-OPERATION>
                          </OPERATIONS>
                          <POSSIBLE-ERRORS>
                            <APPLICATION-ERROR><SHORT-NAME>E_OK</SHORT-NAME><ERROR-CODE>0</ERROR-CODE></APPLICATION-ERROR>
                            <APPLICATION-ERROR><SHORT-NAME>E_NOT_OK</SHORT-NAME><ERROR-CODE>1</ERROR-CODE></APPLICATION-ERROR>
                          </POSSIBLE-ERRORS>
                        </CLIENT-SERVER-INTERFACE>
                        <MODE-SWITCH-INTERFACE>
                          <SHORT-NAME>DcmSessionIf</SHORT-NAME>
                          <MODE-GROUP><SHORT-NAME>DcmDiagnosticSessionControl</SHORT-NAME><TYPE-TREF DEST="MODE-DECLARATION-GROUP">/Modes/DcmDiagnosticSessionControl</TYPE-TREF></MODE-GROUP>
                        </MODE-SWITCH-INTERFACE>
                      </ELEMENTS>
                    </AR-PACKAGE>
                    <AR-PACKAGE>
                      <SHORT-NAME>Swcs</SHORT-NAME>
                      <ELEMENTS>
                        <SERVICE-SW-COMPONENT-TYPE>
                          <SHORT-NAME>Dcm</SHORT-NAME>
                          <PORTS>
                            <P-PORT-PROTOTYPE><SHORT-NAME>PpDcmServices</SHORT-NAME><PROVIDED-INTERFACE-TREF DEST="CLIENT-SERVER-INTERFACE">/PortInterfaces/DCMServices</PROVIDED-INTERFACE-TREF></P-PORT-PROTOTYPE>
                            <P-PORT-PROTOTYPE><SHORT-NAME>PpSession</SHORT-NAME><PROVIDED-INTERFACE-TREF DEST="MODE-SWITCH-INTERFACE">/PortInterfaces/DcmSessionIf</PROVIDED-INTERFACE-TREF></P-PORT-PROTOTYPE>
                          </PORTS>
                          <INTERNAL-BEHAVIORS>
                            <SWC-INTERNAL-BEHAVIOR>
                              <SHORT-NAME>DcmBehavior</SHORT-NAME>
                              <DATA-TYPE-MAPPING-REFS>
                                <DATA-TYPE-MAPPING-REF DEST="DATA-TYPE-MAPPING-SET">/DataTypes/DcmAndComMMappingSet</DATA-TYPE-MAPPING-REF>
                              </DATA-TYPE-MAPPING-REFS>
                              <INCLUDED-DATA-TYPE-SETS>
                                <INCLUDED-DATA-TYPE-SET><DATA-TYPE-REFS>
                                  <DATA-TYPE-REF DEST="IMPLEMENTATION-DATA-TYPE">/DataTypes/Dcm_OpStatusType</DATA-TYPE-REF>
                                </DATA-TYPE-REFS></INCLUDED-DATA-TYPE-SET>
                              </INCLUDED-DATA-TYPE-SETS>
                              <RUNNABLES>
                                <RUNNABLE-ENTITY><SHORT-NAME>Dcm_Main</SHORT-NAME><SYMBOL>Dcm_MainFunction</SYMBOL></RUNNABLE-ENTITY>
                                <RUNNABLE-ENTITY><SHORT-NAME>GetSecurityAttemptCounter</SHORT-NAME><SYMBOL>Dcm_GetSecurityAttemptCounter</SYMBOL></RUNNABLE-ENTITY>
                              </RUNNABLES>
                              <EVENTS>
                                <OPERATION-INVOKED-EVENT>
                                  <SHORT-NAME>InvokeGetSecurityAttemptCounter</SHORT-NAME>
                                  <START-ON-EVENT-REF DEST="RUNNABLE-ENTITY">/Swcs/Dcm/DcmBehavior/GetSecurityAttemptCounter</START-ON-EVENT-REF>
                                  <OPERATION-IREF>
                                    <CONTEXT-P-PORT-REF DEST="P-PORT-PROTOTYPE">/Swcs/Dcm/PpDcmServices</CONTEXT-P-PORT-REF>
                                    <TARGET-PROVIDED-OPERATION-REF DEST="CLIENT-SERVER-OPERATION">/PortInterfaces/DCMServices/GetSecurityAttemptCounter</TARGET-PROVIDED-OPERATION-REF>
                                  </OPERATION-IREF>
                                </OPERATION-INVOKED-EVENT>
                              </EVENTS>
                            </SWC-INTERNAL-BEHAVIOR>
                          </INTERNAL-BEHAVIORS>
                        </SERVICE-SW-COMPONENT-TYPE>
                        <APPLICATION-SW-COMPONENT-TYPE>
                          <SHORT-NAME>AppCtrl</SHORT-NAME>
                          <PORTS>
                            <R-PORT-PROTOTYPE><SHORT-NAME>RpDcm</SHORT-NAME><REQUIRED-INTERFACE-TREF DEST="CLIENT-SERVER-INTERFACE">/PortInterfaces/DCMServices</REQUIRED-INTERFACE-TREF></R-PORT-PROTOTYPE>
                            <R-PORT-PROTOTYPE><SHORT-NAME>RpMetrics</SHORT-NAME><REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PortInterfaces/SrMetrics</REQUIRED-INTERFACE-TREF></R-PORT-PROTOTYPE>
                            <R-PORT-PROTOTYPE><SHORT-NAME>RpSession</SHORT-NAME><REQUIRED-INTERFACE-TREF DEST="MODE-SWITCH-INTERFACE">/PortInterfaces/DcmSessionIf</REQUIRED-INTERFACE-TREF></R-PORT-PROTOTYPE>
                          </PORTS>
                          <INTERNAL-BEHAVIORS>
                            <SWC-INTERNAL-BEHAVIOR>
                              <SHORT-NAME>AppCtrlBehavior</SHORT-NAME>
                              <RUNNABLES>
                                <RUNNABLE-ENTITY><SHORT-NAME>AppCtrl_Step</SHORT-NAME><SYMBOL>AppCtrl_Step</SYMBOL></RUNNABLE-ENTITY>
                              </RUNNABLES>
                            </SWC-INTERNAL-BEHAVIOR>
                          </INTERNAL-BEHAVIORS>
                        </APPLICATION-SW-COMPONENT-TYPE>
                        <COMPOSITION-SW-COMPONENT-TYPE>
                          <SHORT-NAME>TopComp</SHORT-NAME>
                          <COMPONENTS>
                            <SW-COMPONENT-PROTOTYPE><SHORT-NAME>Dcm</SHORT-NAME><TYPE-TREF DEST="SERVICE-SW-COMPONENT-TYPE">/Swcs/Dcm</TYPE-TREF></SW-COMPONENT-PROTOTYPE>
                            <SW-COMPONENT-PROTOTYPE><SHORT-NAME>AppCtrl</SHORT-NAME><TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/Swcs/AppCtrl</TYPE-TREF></SW-COMPONENT-PROTOTYPE>
                          </COMPONENTS>
                          <CONNECTORS>
                            <ASSEMBLY-SW-CONNECTOR>
                              <SHORT-NAME>CsConn</SHORT-NAME>
                              <PROVIDER-IREF><CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Swcs/TopComp/Dcm</CONTEXT-COMPONENT-REF><TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/Swcs/Dcm/PpDcmServices</TARGET-P-PORT-REF></PROVIDER-IREF>
                              <REQUESTER-IREF><CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Swcs/TopComp/AppCtrl</CONTEXT-COMPONENT-REF><TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/Swcs/AppCtrl/RpDcm</TARGET-R-PORT-REF></REQUESTER-IREF>
                            </ASSEMBLY-SW-CONNECTOR>
                            <ASSEMBLY-SW-CONNECTOR>
                              <SHORT-NAME>SessionConn</SHORT-NAME>
                              <PROVIDER-IREF><CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Swcs/TopComp/Dcm</CONTEXT-COMPONENT-REF><TARGET-P-PORT-REF DEST="P-PORT-PROTOTYPE">/Swcs/Dcm/PpSession</TARGET-P-PORT-REF></PROVIDER-IREF>
                              <REQUESTER-IREF><CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Swcs/TopComp/AppCtrl</CONTEXT-COMPONENT-REF><TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/Swcs/AppCtrl/RpSession</TARGET-R-PORT-REF></REQUESTER-IREF>
                            </ASSEMBLY-SW-CONNECTOR>
                          </CONNECTORS>
                        </COMPOSITION-SW-COMPONENT-TYPE>
                      </ELEMENTS>
                    </AR-PACKAGE>
                  </AR-PACKAGES>
                </AUTOSAR>
            """,
        },
    )

    rte_cfg = project.module_managers["Rte"].configuration
    _c(rte_cfg, "Dcm", "RteSwComponentInstance", refs={"RteSoftwareComponentInstanceRef": "/Swcs/TopComp/Dcm"})
    _c(rte_cfg, "AppCtrl", "RteSwComponentInstance", refs={"RteSoftwareComponentInstanceRef": "/Swcs/TopComp/AppCtrl"})

    assert [c.short_name for c in rte_cfg.containers] == ["RteGeneration", "Dcm", "AppCtrl"]
    model, extraction_report = RteModelExtractor.extract(project)
    assert extraction_report.ok, extraction_report.errors
    assert model is not None
    assert len(model.swc_components) == 2
    swcs = {s.swc_type_name: s for s in model.swc_components}
    provider = next(mp for mp in swcs["Dcm"].mode_points if mp.port_name == "PpSession")
    consumer = next(mp for mp in swcs["AppCtrl"].mode_points if mp.port_name == "RpSession")
    assert provider.kind == "SWITCH"
    assert consumer.kind == "ACCESS"
    assert provider.has_state_machine and consumer.has_state_machine
    assert provider.state_var_name and provider.state_var_name == consumer.state_var_name

    out_dir = tmp_path / "gen"
    report = RteSchMGenerator(project, include_phase2_3=True).generate(out_dir, flat=False)
    assert report.ok, report.errors

    comp_dir = out_dir / "Rte/include/Components"
    dcm_h = (comp_dir / "Rte_Dcm.h").read_text(encoding="utf-8")
    app_h = (comp_dir / "Rte_AppCtrl.h").read_text(encoding="utf-8")
    dcm_type_h = (comp_dir / "Rte_Dcm_Type.h").read_text(encoding="utf-8")
    app_type_h = (comp_dir / "Rte_AppCtrl_Type.h").read_text(encoding="utf-8")

    # 1. C/S application error macros emitted on BOTH provider (P-port) and requester (R-port) SWCs
    for hdr in (dcm_h, app_h):
        assert "#   define RTE_E_DCMServices_E_NOT_OK (1U)" in hdr
        assert "#   define RTE_E_DCMServices_E_OK (0U)" in hdr

    # 2. INCLUDED-DATA-TYPE-SETS COMPU literals
    assert "#   define DCM_INITIAL (0U)" in dcm_type_h
    assert "#   define DCM_PENDING (1U)" in dcm_type_h

    # 3. DATA-TYPE-MAPPING-REFS mode group
    assert "typedef ComMMode_ReferenceType Rte_ModeType_ComMMode;" in dcm_type_h
    assert "# define RTE_MODE_Dcm_ComMMode_COMM_NO_COMMUNICATION (0U)" in dcm_type_h
    assert "# define RTE_TRANSITION_Dcm_ComMMode (2U)" in dcm_type_h

    # 4. Component-prefixed Mode macro naming parity + ON-TRANSITION-VALUE
    assert "# define RTE_MODE_Dcm_DcmDiagnosticSessionControl_DEFAULT_SESSION (1U)" in dcm_type_h
    assert "# define RTE_MODE_Dcm_DcmDiagnosticSessionControl_EXTENDED_SESSION (3U)" in dcm_type_h
    assert "# define RTE_TRANSITION_Dcm_DcmDiagnosticSessionControl (255U)" in dcm_type_h
    assert "RTE_MODE_Dcm_DiagnosticSessionControlType_" not in dcm_type_h

    # 5. ADT LowerLimit / UpperLimit macros (unsigned vs signed, skipping INF & IMPL-only)
    assert "#   define Sig_AcCurrent_adt_LowerLimit (2000U)" in app_type_h
    assert "#   define Sig_AcCurrent_adt_UpperLimit (10000U)" in app_type_h
    assert "#   define Sig_SignedTrq_adt_LowerLimit (-100)" in app_type_h
    assert "#   define Sig_SignedTrq_adt_UpperLimit (100)" in app_type_h
    assert "Sig_Float_adt_LowerLimit" not in app_type_h
    assert "ImplBoundedType_LowerLimit" not in app_type_h

    # 6. C99 compilation check of both SWC headers and Rte_<OsApp>.c (validates _mode_init_macro match!)
    stubs = tmp_path / "stubs"
    _write_c99_stubs(stubs)
    (out_dir / "Rte/include/Dcm_MemMap.h").write_text("/* stub */\n", encoding="utf-8")
    (out_dir / "Rte/include/AppCtrl_MemMap.h").write_text("/* stub */\n", encoding="utf-8")
    generate_platform_artifacts(project, out_dir, flat=False, include_memmap=True, include_comstack=False, include_vbrs=False, compiler="host")
    # Application headers guard against being included together, so each SWC is checked in its own TU.
    dcm_c = tmp_path / "check_dcm.c"
    dcm_c.write_text(
        dedent("""\
            #include "Os.h"
            #include "Rte_Dcm.h"
            uint8 v1 = RTE_MODE_Dcm_DcmDiagnosticSessionControl_DEFAULT_SESSION;
            uint8 v2 = DCM_PENDING;
            Std_ReturnType err = RTE_E_DCMServices_E_NOT_OK;
        """),
        encoding="utf-8",
    )
    app_c = tmp_path / "check_app.c"
    app_c.write_text(
        dedent("""\
            #include "Os.h"
            #include "Rte_AppCtrl.h"
            sint16 v3 = Sig_SignedTrq_adt_LowerLimit;
            uint16 v4 = Sig_AcCurrent_adt_UpperLimit;
        """),
        encoding="utf-8",
    )
    include_dirs = [stubs, out_dir / "Rte/include", comp_dir, out_dir / "MemMap/include"]
    partition_c = out_dir / "Rte/src/Rte_SystemApplication_OsCore0.c"
    partition_text = partition_c.read_text(encoding="utf-8")
    assert (
        f"{provider.state_var_name} = RTE_MODE_Dcm_DcmDiagnosticSessionControl_DEFAULT_SESSION;"
        in partition_text
    )
    for source in (dcm_c, app_c, partition_c, out_dir / "Rte/src/Rte.c"):
        _compile_c99(source, include_dirs)


def test_fix3_memmap_sections_and_eb_template_supplement(tmp_path: Path):
    project, proj_dir = _build_base_rte_project(
        tmp_path,
        {
            "Developer/App.arxml": """\
                <?xml version="1.0" encoding="UTF-8"?>
                <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
                  <AR-PACKAGES>
                    <AR-PACKAGE>
                      <SHORT-NAME>Swcs</SHORT-NAME>
                      <ELEMENTS>
                        <APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>McuFsmComponent</SHORT-NAME></APPLICATION-SW-COMPONENT-TYPE>
                      </ELEMENTS>
                    </AR-PACKAGE>
                  </AR-PACKAGES>
                </AUTOSAR>
            """
        },
        extra_modules=("MemMap", "CanIf"),
    )
    _c(project.module_managers["Rte"].configuration, "McuFsmInst", "RteSwComponentInstance", refs={"RteSoftwareComponentInstanceRef": "/Swcs/McuFsmComponent"})

    assert [c.short_name for c in project.module_managers["Rte"].configuration.containers] == [
        "RteGeneration", "MemMap", "CanIf", "McuFsmInst",
    ]

    sections = _rte_partition_sections(project)
    sec_names = {s[0] for s in sections}
    assert "MCUFSMCOMPONENT_APPL_CODE" in sec_names
    assert "OSTASK_MAIN_CODE" in sec_names

    out_dir = tmp_path / "gen"
    cfg_h = out_dir / "MemMap/include/MemMap_Cfg.h"
    cfg_h.parent.mkdir(parents=True, exist_ok=True)
    cfg_h.write_text("/* EB template MemMap_Cfg.h */\n#define MEMMAP_CFG_SENTINEL 1\n", encoding="utf-8")

    rep = _supplement_memmap_headers(project, out_dir, flat=False, compiler="host")
    rte_mm = out_dir / "MemMap/include/Rte_MemMap.h"
    canif_mm = out_dir / "MemMap/include/CanIf_MemMap.h"
    assert rte_mm in rep.generated_files
    assert canif_mm in rep.generated_files
    assert "RTE_START_SEC_MCUFSMCOMPONENT_APPL_CODE" in rte_mm.read_text(encoding="utf-8")
    assert "MEMMAP_CFG_SENTINEL" in cfg_h.read_text(encoding="utf-8")

    stubs = tmp_path / "stubs"
    _write_c99_stubs(stubs)
    check_mm = tmp_path / "check_mm.c"
    check_mm.write_text(
        dedent("""\
            #include "Std_Types.h"
            #define RTE_START_SEC_MCUFSMCOMPONENT_APPL_CODE
            #include "Rte_MemMap.h"
            #define RTE_STOP_SEC_MCUFSMCOMPONENT_APPL_CODE
            #include "Rte_MemMap.h"
        """),
        encoding="utf-8",
    )
    _compile_c99(check_mm, [stubs, out_dir / "MemMap/include"])


def test_schm_sdk_inventory_does_not_activate_unselected_modules(tmp_path: Path):
    project, root = _build_base_rte_project(
        tmp_path,
        {
            "InternalBehavior/Eth_ib_bswmd.arxml": '<AUTOSAR xmlns="http://autosar.org/schema/r4.0"/>',
            "McalSettings/Settings_Eth.xml": """\
                <Synchronization>
                  <ModuleName>Eth</ModuleName>
                  <ExclusiveArea name="SetControllerMode"/>
                  <Event entityName="Eth_MainFunction"/>
                </Synchronization>
            """,
            "McalSchM/SchM_Mcu.h": "extern void SchM_Enter_Mcu_InitClock(void);",
        },
        extra_modules=("Mcu",),
    )
    project.module_entries = {
        name: ModuleEntry(name, f"/MICROSAR/{name}", 0, f"config/{name}.arxml")
        for name in project.module_managers
    }
    integration = root / "integration"
    integration.mkdir(exist_ok=True)
    (integration / "SchM_CustomDrv.h").write_text(
        "extern void SchM_Enter_CustomDrv_Lock(void);", encoding="utf-8",
    )
    out = tmp_path / "gen"
    report = RteSchMGenerator(project, include_phase2_3=True).generate(out, flat=False)
    assert report.ok, report.errors
    headers = out / "Rte/include"
    assert (headers / "SchM_Mcu.h").is_file()
    assert (headers / "SchM_CustomDrv.h").is_file()
    assert not (headers / "SchM_Eth.h").exists()
    assert not (headers / "SchM_Eth_Type.h").exists()
    assert "SchM_Enter_Eth_" not in (out / "Rte/src/Rte.c").read_text(encoding="utf-8")


@pytest.mark.parametrize(
    ("legacy_stub", "force"),
    [(False, False), (True, False), (True, True)],
    ids=["fresh", "preserved-legacy-stub", "forced-preserved-legacy-stub"],
)
def test_fix4_mcal_settings_and_schm_header_autodiscovery_and_generation(
    tmp_path: Path, legacy_stub: bool, force: bool,
):
    project, proj_dir = _build_base_rte_project(
        tmp_path,
        {
            # 401B-style empty stub registering Mcu as an active IB module
            "InternalBehavior/Mcu_ib_bswmd.arxml": """\
                <?xml version="1.0" encoding="UTF-8"?>
                <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
                  <AR-PACKAGES><AR-PACKAGE><SHORT-NAME>THA6_AS440</SHORT-NAME></AR-PACKAGE></AR-PACKAGES>
                </AUTOSAR>
            """,
        },
        extra_modules=("Can",),
    )

    # 1. Settings_Can.xml (CDATA <Synchronization>) in system/McalSettings/
    mcal_settings = proj_dir / "system/McalSettings"
    mcal_settings.mkdir(parents=True, exist_ok=True)
    (mcal_settings / "Settings_Can.xml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <Settings>
              <XmlSetting Name="Xml"><![CDATA[
                <Synchronization>
                  <BswImplementationName>/THA6_AS440/Can_Impl</BswImplementationName>
                  <ModuleName>Can</ModuleName>
                  <ExclusiveAreas>
                    <ExclusiveArea name="TxProcessing"/>
                    <ExclusiveArea name="DisableControllerInterrupts"/>
                  </ExclusiveAreas>
                  <TimingEvents>
                    <Event entityName="Can_MainFunction_Write" value="0.001"/>
                  </TimingEvents>
                </Synchronization>
              ]]></XmlSetting>
            </Settings>
        """),
        encoding="utf-8",
    )

    # 2. Sample SchM_*.h headers in system/McalSchM/ + macro/comment noise check
    mcal_schm = proj_dir / "system/McalSchM"
    mcal_schm.mkdir(parents=True, exist_ok=True)
    (mcal_schm / "SchM_Can.h").write_text(
        dedent("""\
            #ifndef SCHM_CAN_H
            #define SCHM_CAN_H
            /* #define SchM_Enter_Can_CommentedOut() */
            #define SchM_Enter_Can_MacroOnly() SuspendAllInterrupts()
            extern void SchM_Enter_Can_TxProcessing(void);
            extern void SchM_Enter_Can_WriteMsgObj(void);
            #endif
        """),
        encoding="utf-8",
    )
    (mcal_schm / "SchM_Mcu.h").write_text(
        dedent("""\
            #ifndef SCHM_MCU_H
            #define SCHM_MCU_H
            extern void SchM_Enter_Mcu_InitClock(void);
            extern void SchM_Exit_Mcu_InitClock(void);
            #endif
        """),
        encoding="utf-8",
    )
    # Unregistered and unloaded module should NOT be emitted automatically
    (mcal_schm / "SchM_Sent.h").write_text(
        "extern void SchM_Enter_Sent_DeInit(void);\n",
        encoding="utf-8",
    )

    # 3. User-placed integration/SchM_CustomDrv.h (always picked up via extra_dirs)
    integ_dir = proj_dir / "integration"
    integ_dir.mkdir(parents=True, exist_ok=True)
    (integ_dir / "SchM_CustomDrv.h").write_text(
        dedent("""\
            #include "Compiler.h"
            FUNC(void, RTE_CODE) SchM_Enter_CustomDrv_Lock(void);
            FUNC(void, RTE_CODE) SchM_Exit_CustomDrv_Lock(void);
        """),
        encoding="utf-8",
    )

    ib_idx = BswIbIndex.load_directory(proj_dir / "system", extra_dirs=[integ_dir])
    assert "Mcu" in ib_idx.registered_ib_modules
    can_bmd = ib_idx.by_module_name["Can"][0]
    assert can_bmd.exclusive_areas == ["TxProcessing", "DisableControllerInterrupts", "WriteMsgObj"]
    assert "MacroOnly" not in can_bmd.exclusive_areas
    assert "CommentedOut" not in can_bmd.exclusive_areas
    assert ("Can_MainFunction_Write", "Can_MainFunction_Write") in can_bmd.schedulable_entities

    # No explicit BSW instance, SWC, or task mapping may enable C generation here.
    assert [c.short_name for c in project.module_managers["Rte"].configuration.containers] == ["RteGeneration"]
    model, report = RteModelExtractor.extract(project)
    assert report.ok, report.errors
    assert model is not None
    bsw_by_name = {b.api_name: b for b in model.bsw_modules}
    assert {"Can", "Mcu", "CustomDrv"} <= set(bsw_by_name)
    assert "Sent" not in bsw_by_name
    assert not model.swc_components
    assert not model.task_schedules
    assert not model.is_postbuild_selectable
    assert all(ea.generate_function for b in bsw_by_name.values() for ea in b.exclusive_areas)

    out_dir = tmp_path / "gen"
    type_h = out_dir / "Rte/include/Rte_Type.h"
    legacy_text = dedent("""\
        /* Preserved legacy RTE type stub with user additions. */
        #ifndef RTE_TYPE_H
        #define RTE_TYPE_H
        #include "Rte.h"
        #include "Rte_Cfg.h"
        typedef uint8 UserPreservedType;
        #endif
    """)
    if legacy_stub:
        type_h.parent.mkdir(parents=True, exist_ok=True)
        type_h.write_text(legacy_text, encoding="utf-8")
        legacy_bytes = type_h.read_bytes()
    generator = RteSchMGenerator(project, include_phase2_3=True)
    gen_rep = generator.generate(out_dir, flat=False, force=force)
    assert gen_rep.ok, gen_rep.errors
    if legacy_stub:
        assert type_h in gen_rep.preserved_files
        assert type_h.read_bytes() == legacy_bytes
        cfg_h = (out_dir / "Rte/include/Rte_Cfg.h").read_text(encoding="utf-8")
        for name, value in (("UNINIT", 0), ("SCHM_START", 1), ("SCHM_INIT", 2), ("INIT", 3)):
            assert f"# define RTE_STATE_{name} " in cfg_h
            definition = next(line for line in cfg_h.splitlines() if line.startswith(f"# define RTE_STATE_{name} "))
            assert definition.endswith(f"({value}U)")
    assert (out_dir / "Rte/include/SchM_Can.h").is_file()
    assert (out_dir / "Rte/include/SchM_Mcu.h").is_file()
    assert (out_dir / "Rte/include/SchM_CustomDrv.h").is_file()
    assert not (out_dir / "Rte/include/SchM_Sent.h").exists()

    rte_c = (out_dir / "Rte/src/Rte.c").read_text(encoding="utf-8")
    for fn in (
        "SchM_Enter_Can_TxProcessing",
        "SchM_Exit_Can_TxProcessing",
        "SchM_Enter_Can_WriteMsgObj",
        "SchM_Exit_Can_WriteMsgObj",
        "SchM_Enter_Mcu_InitClock",
        "SchM_Exit_Mcu_InitClock",
        "SchM_Enter_CustomDrv_Lock",
        "SchM_Exit_CustomDrv_Lock",
    ):
        assert f"FUNC(void, RTE_CODE) {fn}(void)" in rte_c

    # Verify C99 syntax compilation of generated Rte.c & SchM_*.h
    stubs = tmp_path / "stubs"
    _write_c99_stubs(stubs)
    (out_dir / "Rte/include/Can_MemMap.h").write_text("/* stub */\n", encoding="utf-8")
    generate_platform_artifacts(
        project, out_dir, flat=False, include_memmap=True, include_comstack=False, include_vbrs=False, compiler="host"
    )
    include_dirs = [stubs, out_dir / "Rte/include", out_dir / "MemMap/include"]
    _compile_c99(out_dir / "Rte/src/Rte.c", include_dirs)

    # Link actual MCAL callers, not just syntax-check the declarations/definitions.
    caller_c = tmp_path / "check_mcal_link.c"
    caller_c.write_text(
        dedent("""\
            #include "SchM_Can.h"
            #include "SchM_Mcu.h"
            #include "SchM_CustomDrv.h"
            int main(void)
            {
              SchM_Enter_Can_TxProcessing();
              SchM_Exit_Can_TxProcessing();
              SchM_Enter_Can_DisableControllerInterrupts();
              SchM_Exit_Can_DisableControllerInterrupts();
              SchM_Enter_Can_WriteMsgObj();
              SchM_Exit_Can_WriteMsgObj();
              SchM_Enter_Mcu_InitClock();
              SchM_Exit_Mcu_InitClock();
              SchM_Enter_CustomDrv_Lock();
              SchM_Exit_CustomDrv_Lock();
              return 0;
            }
        """),
        encoding="utf-8",
    )
    compiler = shutil.which("clang") or shutil.which("cc")
    assert compiler is not None  # _compile_c99 already skips when unavailable.
    executable = tmp_path / "check_mcal_link"
    command = [compiler, "-std=c99", "-Wall", "-Wextra", "-Werror"]
    for directory in include_dirs:
        command.extend(["-I", str(directory)])
    command.extend([
        str(out_dir / "Rte/src/Rte.c"),
        str(out_dir / "Rte/src/Rte_SystemApplication_OsCore0.c"),
        str(caller_c), "-o", str(executable),
    ])
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stderr
    result = subprocess.run([str(executable)], capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stderr

    before = {path: path.read_bytes() for path in (out_dir / "Rte").rglob("*") if path.is_file()}
    repeated = generator.generate(out_dir, flat=False)
    assert repeated.ok, repeated.errors
    assert not repeated.generated_files
    assert {path: path.read_bytes() for path in (out_dir / "Rte").rglob("*") if path.is_file()} == before


@pytest.mark.parametrize("macro_ea", [False, True], ids=["empty", "macro-only"])
def test_bsw_headers_without_function_areas_do_not_generate_c(tmp_path: Path, macro_ea: bool):
    project, _ = _build_base_rte_project(tmp_path, {}, extra_modules=("Can",))
    if macro_ea:
        rte_cfg = project.module_managers["Rte"].configuration
        can_inst = _c(rte_cfg, "Can", "/MICROSAR/Rte/RteBswModuleInstance", refs={
            "RteBswModuleConfigurationRef": "/ActiveEcuC/Can",
        })
        _c(can_inst, "Lock", "/MICROSAR/Rte/RteBswModuleInstance/RteBswExclusiveAreaImpl", refs={
            "RteBswExclusiveAreaRef": "/Can/Lock",
        })
    out_dir = tmp_path / "gen"
    report = RteSchMGenerator(project, include_phase2_3=True).generate(out_dir, flat=False)
    assert report.ok, report.errors
    assert not (out_dir / "Rte/src").exists()
    if macro_ea:
        header = (out_dir / "Rte/include/SchM_Can.h").read_text(encoding="utf-8")
        assert "# define SchM_Enter_Can_Lock() SuspendAllInterrupts()" in header


def test_pr_port_prototype_sr_send_binding(tmp_path: Path):
    """PR-PORT-PROTOTYPE S/R port emits Rte_Write when connected as provider and sent."""
    project, _ = _build_base_rte_project(
        tmp_path,
        {
            "Developer/PrPortTest.arxml": """\
                <?xml version="1.0" encoding="UTF-8"?>
                <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
                  <AR-PACKAGES>
                    <AR-PACKAGE>
                      <SHORT-NAME>AUTOSAR_Platform</SHORT-NAME>
                      <AR-PACKAGES>
                        <AR-PACKAGE>
                          <SHORT-NAME>BaseTypes</SHORT-NAME>
                          <ELEMENTS>
                            <SW-BASE-TYPE><SHORT-NAME>uint8</SHORT-NAME><NATIVE-DECLARATION>uint8</NATIVE-DECLARATION></SW-BASE-TYPE>
                          </ELEMENTS>
                        </AR-PACKAGE>
                        <AR-PACKAGE>
                          <SHORT-NAME>ImplementationDataTypes</SHORT-NAME>
                          <ELEMENTS>
                            <IMPLEMENTATION-DATA-TYPE>
                              <SHORT-NAME>uint8</SHORT-NAME><CATEGORY>VALUE</CATEGORY>
                              <SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>
                                <BASE-TYPE-REF DEST="SW-BASE-TYPE">/AUTOSAR_Platform/BaseTypes/uint8</BASE-TYPE-REF>
                              </SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>
                              <TYPE-EMITTER>Platform_Types.h</TYPE-EMITTER>
                            </IMPLEMENTATION-DATA-TYPE>
                          </ELEMENTS>
                        </AR-PACKAGE>
                      </AR-PACKAGES>
                    </AR-PACKAGE>
                    <AR-PACKAGE>
                      <SHORT-NAME>PortInterfaces</SHORT-NAME>
                      <ELEMENTS>
                        <SENDER-RECEIVER-INTERFACE>
                          <SHORT-NAME>If_Status</SHORT-NAME>
                          <DATA-ELEMENTS>
                            <VARIABLE-DATA-PROTOTYPE>
                              <SHORT-NAME>Status</SHORT-NAME>
                              <TYPE-TREF DEST="IMPLEMENTATION-DATA-TYPE">/AUTOSAR_Platform/ImplementationDataTypes/uint8</TYPE-TREF>
                            </VARIABLE-DATA-PROTOTYPE>
                          </DATA-ELEMENTS>
                        </SENDER-RECEIVER-INTERFACE>
                      </ELEMENTS>
                    </AR-PACKAGE>
                    <AR-PACKAGE>
                      <SHORT-NAME>ComponentTypes</SHORT-NAME>
                      <ELEMENTS>
                        <APPLICATION-SW-COMPONENT-TYPE>
                          <SHORT-NAME>SenderSwc</SHORT-NAME>
                          <PORTS>
                            <PR-PORT-PROTOTYPE>
                              <SHORT-NAME>PP_Status</SHORT-NAME>
                              <PROVIDED-COM-SPECS>
                                <NONQUEUED-SENDER-COM-SPEC>
                                  <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_Status/Status</DATA-ELEMENT-REF>
                                  <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>0</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
                                </NONQUEUED-SENDER-COM-SPEC>
                              </PROVIDED-COM-SPECS>
                              <REQUIRED-COM-SPECS>
                                <NONQUEUED-RECEIVER-COM-SPEC>
                                  <DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_Status/Status</DATA-ELEMENT-REF>
                                  <INIT-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>0</VALUE></NUMERICAL-VALUE-SPECIFICATION></INIT-VALUE>
                                </NONQUEUED-RECEIVER-COM-SPEC>
                              </REQUIRED-COM-SPECS>
                              <PROVIDED-REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PortInterfaces/If_Status</PROVIDED-REQUIRED-INTERFACE-TREF>
                            </PR-PORT-PROTOTYPE>
                          </PORTS>
                          <INTERNAL-BEHAVIORS>
                            <SWC-INTERNAL-BEHAVIOR>
                              <SHORT-NAME>SenderSwc_IB</SHORT-NAME>
                              <RUNNABLES>
                                <RUNNABLE-ENTITY>
                                  <SHORT-NAME>SenderMain</SHORT-NAME>
                                  <DATA-SEND-POINTS>
                                    <VARIABLE-ACCESS>
                                      <SHORT-NAME>SEND_Status</SHORT-NAME>
                                      <ACCESSED-VARIABLE>
                                        <AUTOSAR-VARIABLE-IREF>
                                          <PORT-PROTOTYPE-REF DEST="PR-PORT-PROTOTYPE">/ComponentTypes/SenderSwc/PP_Status</PORT-PROTOTYPE-REF>
                                          <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_Status/Status</TARGET-DATA-PROTOTYPE-REF>
                                        </AUTOSAR-VARIABLE-IREF>
                                      </ACCESSED-VARIABLE>
                                    </VARIABLE-ACCESS>
                                  </DATA-SEND-POINTS>
                                  <SYMBOL>SenderMain</SYMBOL>
                                </RUNNABLE-ENTITY>
                              </RUNNABLES>
                            </SWC-INTERNAL-BEHAVIOR>
                          </INTERNAL-BEHAVIORS>
                        </APPLICATION-SW-COMPONENT-TYPE>
                        <APPLICATION-SW-COMPONENT-TYPE>
                          <SHORT-NAME>ReceiverSwc</SHORT-NAME>
                          <PORTS>
                            <R-PORT-PROTOTYPE>
                              <SHORT-NAME>RP_Status</SHORT-NAME>
                              <REQUIRED-INTERFACE-TREF DEST="SENDER-RECEIVER-INTERFACE">/PortInterfaces/If_Status</REQUIRED-INTERFACE-TREF>
                            </R-PORT-PROTOTYPE>
                          </PORTS>
                          <INTERNAL-BEHAVIORS>
                            <SWC-INTERNAL-BEHAVIOR>
                              <SHORT-NAME>ReceiverSwc_IB</SHORT-NAME>
                              <RUNNABLES>
                                <RUNNABLE-ENTITY>
                                  <SHORT-NAME>ReceiverMain</SHORT-NAME>
                                  <DATA-RECEIVE-POINT-BY-ARGUMENTS>
                                    <VARIABLE-ACCESS>
                                      <SHORT-NAME>REC_Status</SHORT-NAME>
                                      <ACCESSED-VARIABLE>
                                        <AUTOSAR-VARIABLE-IREF>
                                          <PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/ReceiverSwc/RP_Status</PORT-PROTOTYPE-REF>
                                          <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/PortInterfaces/If_Status/Status</TARGET-DATA-PROTOTYPE-REF>
                                        </AUTOSAR-VARIABLE-IREF>
                                      </ACCESSED-VARIABLE>
                                    </VARIABLE-ACCESS>
                                  </DATA-RECEIVE-POINT-BY-ARGUMENTS>
                                  <SYMBOL>ReceiverMain</SYMBOL>
                                </RUNNABLE-ENTITY>
                              </RUNNABLES>
                            </SWC-INTERNAL-BEHAVIOR>
                          </INTERNAL-BEHAVIORS>
                        </APPLICATION-SW-COMPONENT-TYPE>
                        <COMPOSITION-SW-COMPONENT-TYPE>
                          <SHORT-NAME>TopComposition</SHORT-NAME>
                          <COMPONENTS>
                            <SW-COMPONENT-PROTOTYPE>
                              <SHORT-NAME>SenderInst</SHORT-NAME>
                              <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/ComponentTypes/SenderSwc</TYPE-TREF>
                            </SW-COMPONENT-PROTOTYPE>
                            <SW-COMPONENT-PROTOTYPE>
                              <SHORT-NAME>ReceiverInst</SHORT-NAME>
                              <TYPE-TREF DEST="APPLICATION-SW-COMPONENT-TYPE">/ComponentTypes/ReceiverSwc</TYPE-TREF>
                            </SW-COMPONENT-PROTOTYPE>
                          </COMPONENTS>
                          <CONNECTORS>
                            <ASSEMBLY-SW-CONNECTOR>
                              <SHORT-NAME>Conn_Status</SHORT-NAME>
                              <PROVIDER-IREF>
                                <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/ComponentTypes/TopComposition/SenderInst</CONTEXT-COMPONENT-REF>
                                <TARGET-P-PORT-REF DEST="PR-PORT-PROTOTYPE">/ComponentTypes/SenderSwc/PP_Status</TARGET-P-PORT-REF>
                              </PROVIDER-IREF>
                              <REQUESTER-IREF>
                                <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/ComponentTypes/TopComposition/ReceiverInst</CONTEXT-COMPONENT-REF>
                                <TARGET-R-PORT-REF DEST="R-PORT-PROTOTYPE">/ComponentTypes/ReceiverSwc/RP_Status</TARGET-R-PORT-REF>
                              </REQUESTER-IREF>
                            </ASSEMBLY-SW-CONNECTOR>
                          </CONNECTORS>
                        </COMPOSITION-SW-COMPONENT-TYPE>
                      </ELEMENTS>
                    </AR-PACKAGE>
                  </AR-PACKAGES>
                </AUTOSAR>
            """,
        },
    )
    rte_cfg = project.module_managers["Rte"].configuration
    for inst_name, comp_ref in (
        ("SenderInst", "/ComponentTypes/TopComposition/SenderInst"),
        ("ReceiverInst", "/ComponentTypes/TopComposition/ReceiverInst"),
    ):
        inst = _c(rte_cfg, inst_name, "/MICROSAR/Rte/RteSwComponentInstance", refs={
            "RteSoftwareComponentInstanceRef": comp_ref,
        })
        assert inst is not None

    out_dir = tmp_path / "gen"
    report = RteSchMGenerator(project, include_phase2_3=True).generate(out_dir, flat=False)
    assert report.ok, report.errors

    sender_h = (out_dir / "Rte/include/Components/Rte_SenderSwc.h").read_text(encoding="utf-8")
    assert "Rte_Write_PP_Status_Status" in sender_h
    assert "Rte_SenderInst_PP_Status_Status" in sender_h
    assert "Rte_Read_PP_Status_Status" not in sender_h


def test_wdg_mcal_does_not_collide_with_wdg_30_sbc_ib(tmp_path: Path):
    """Vendor-aliased Wdg_30_Sbc_ib_bswmd.arxml (SHORT-NAME Wdg) stays separate from MCAL Wdg Settings."""
    sys_dir = tmp_path / "system"
    ib_dir = sys_dir / "InternalBehavior"
    cfg_dir = sys_dir / "McalSettings"
    integ_dir = tmp_path / "integration"
    ib_dir.mkdir(parents=True, exist_ok=True)
    cfg_dir.mkdir(parents=True, exist_ok=True)
    integ_dir.mkdir(parents=True, exist_ok=True)

    (ib_dir / "Wdg_30_Sbc_ib_bswmd.arxml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <AUTOSAR xmlns="http://autosar.org/schema/r4.0">
              <AR-PACKAGES>
                <AR-PACKAGE>
                  <SHORT-NAME>MICROSAR</SHORT-NAME>
                  <AR-PACKAGES>
                    <AR-PACKAGE>
                      <SHORT-NAME>Wdg_30_Sbc_ib_bswmd</SHORT-NAME>
                      <AR-PACKAGES>
                        <AR-PACKAGE>
                          <SHORT-NAME>BswModuleDescriptions</SHORT-NAME>
                          <ELEMENTS>
                            <BSW-MODULE-DESCRIPTION>
                              <SHORT-NAME>Wdg</SHORT-NAME>
                              <INTERNAL-BEHAVIORS>
                                <BSW-INTERNAL-BEHAVIOR>
                                  <SHORT-NAME>WdgBehavior</SHORT-NAME>
                                  <EXCLUSIVE-AREAS>
                                    <EXCLUSIVE-AREA><SHORT-NAME>WDG_30_SBC_EXCLUSIVE_AREA_0</SHORT-NAME></EXCLUSIVE-AREA>
                                    <EXCLUSIVE-AREA><SHORT-NAME>WDG_30_SBC_EXCLUSIVE_AREA_1</SHORT-NAME></EXCLUSIVE-AREA>
                                  </EXCLUSIVE-AREAS>
                                </BSW-INTERNAL-BEHAVIOR>
                              </INTERNAL-BEHAVIORS>
                            </BSW-MODULE-DESCRIPTION>
                          </ELEMENTS>
                        </AR-PACKAGE>
                      </AR-PACKAGES>
                    </AR-PACKAGE>
                  </AR-PACKAGES>
                </AR-PACKAGE>
              </AR-PACKAGES>
            </AUTOSAR>
        """),
        encoding="utf-8",
    )
    (cfg_dir / "Settings_Wdg.xml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <Settings>
              <Synchronization>
                <BswImplementationName>/THA6_AS440/Wdg_Impl</BswImplementationName>
                <ModuleName>Wdg</ModuleName>
                <ExclusiveAreas>
                  <ExclusiveArea name="Init"/>
                  <ExclusiveArea name="SetMode"/>
                </ExclusiveAreas>
              </Synchronization>
            </Settings>
        """),
        encoding="utf-8",
    )
    (integ_dir / "Settings_Mcal.xml").write_text(
        dedent("""\
            <?xml version="1.0" encoding="UTF-8"?>
            <Settings>
              <Synchronization>
                <ModuleName>Wdg</ModuleName>
                <ExclusiveAreas>
                  <ExclusiveArea name="ISRHandler"/>
                  <ExclusiveArea name="Init"/>
                  <ExclusiveArea name="SetMode"/>
                  <ExclusiveArea name="SetTriggerCondition"/>
                </ExclusiveAreas>
              </Synchronization>
            </Settings>
        """),
        encoding="utf-8",
    )

    ib_index = BswIbIndex.load_directory(sys_dir, extra_dirs=[integ_dir])
    wdg_entries = ib_index.by_module_name["Wdg"]
    assert len(wdg_entries) == 2

    sbc_entry = next(e for e in wdg_entries if e.has_ib_arxml)
    mcal_entry = next(e for e in wdg_entries if not e.has_ib_arxml)

    assert sbc_entry.exclusive_areas == [
        "WDG_30_SBC_EXCLUSIVE_AREA_0",
        "WDG_30_SBC_EXCLUSIVE_AREA_1",
    ]
    assert mcal_entry.default_generate_function is True
    assert set(mcal_entry.exclusive_areas) == {
        "Init",
        "SetMode",
        "ISRHandler",
        "SetTriggerCondition",
    }
