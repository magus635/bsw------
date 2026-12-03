"""Minimal MISRA-C:2012-compliant Os/EcuM stubs for standalone BRS ADS link checks."""
from __future__ import annotations

from pathlib import Path
from typing import Dict

STUB_SOURCES: Dict[str, str] = {
    "brs_os_ecum_stubs.c": """\
/**********************************************************************************************************************
 * File: brs_os_ecum_stubs.c
 * Minimal Os / EcuM integration stubs for offline BRS compile/link verification.
 *********************************************************************************************************************/

#include "Std_Types.h"

void Os_InitMemory(void);
void Os_Init(void);
void Os_InitialEnableInterruptSources(void);
void EcuM_Init(void);
void EcuM_StartupTwo(void);
void StartNonAutosarCore(uint16 CoreID, uint8 *Status);

void Os_InitMemory(void)
{
  /* Stub for standalone BRS link check. */
}

void Os_Init(void)
{
  /* Stub for standalone BRS link check. */
}

void Os_InitialEnableInterruptSources(void)
{
  /* Stub for standalone BRS link check. */
}

void EcuM_Init(void)
{
  /* Stub for standalone BRS link check. */
}

void EcuM_StartupTwo(void)
{
  /* Stub for standalone BRS link check. */
}

void StartNonAutosarCore(uint16 CoreID, uint8 *Status)
{
  (void)CoreID;
  if (Status != (uint8 *)0)
  {
    *Status = 0u;
  }
}
""",
}

FALLBACK_HEADERS: Dict[str, str] = {
    "Os.h": """\
#ifndef BRS_LINK_CHECK_OS_H
#define BRS_LINK_CHECK_OS_H

#include "Std_Types.h"

typedef uint16 CoreIdType;
typedef uint8 StatusType;

void Os_InitMemory(void);
void Os_Init(void);
void Os_InitialEnableInterruptSources(void);
void StartNonAutosarCore(uint16 CoreID, uint8 *Status);

#endif /* BRS_LINK_CHECK_OS_H */
""",
    "EcuM.h": """\
#ifndef BRS_LINK_CHECK_ECUM_H
#define BRS_LINK_CHECK_ECUM_H

void EcuM_Init(void);
void EcuM_StartupTwo(void);

#endif /* BRS_LINK_CHECK_ECUM_H */
""",
}


def write_stubs(stub_dir: Path, existing_include_dirs: tuple[Path, ...] = ()) -> tuple[Path, Path]:
    """Write stub C source and any missing fallback headers under ``stub_dir``.

    Returns ``(stub_src_dir, stub_inc_dir)``.
    """
    src_dir = stub_dir / "src"
    inc_dir = stub_dir / "include"
    src_dir.mkdir(parents=True, exist_ok=True)
    inc_dir.mkdir(parents=True, exist_ok=True)

    for filename, content in STUB_SOURCES.items():
        (src_dir / filename).write_text(content, encoding="utf-8", newline="\n")

    for hdr_name, content in FALLBACK_HEADERS.items():
        already_provided = any((d / hdr_name).is_file() for d in existing_include_dirs)
        if not already_provided:
            (inc_dir / hdr_name).write_text(content, encoding="utf-8", newline="\n")

    return src_dir, inc_dir

