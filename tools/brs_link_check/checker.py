"""ADS armclang/armlink compilation and link verification driver for generated BRS files.

Copies Vector static BrsMain/BrsHw sources into a temporary directory (never modifying
originals), compiles them together with generated vBRS + vLinkGen files and Os/EcuM stubs
under `-DBRS_COMP_LLVMHIGHTEC`, links using the generated scatter and steering files with
`--datacompressor=off`, and verifies the resulting `.map` file.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

from autosar_configurator.core.memmap.config import MemoryMapConfig
from autosar_configurator.core.memmap.init_tables import ADS_STEERING_FILE_NAME, InitTableResult

from .map_parser import LinkCheckReport, parse_armlink_map, verify_link_map
from .stubs import write_stubs

ADS_ARMCLANG_ENV = "ADS_ARMCLANG"
ADS_ARMLINK_ENV = "ADS_ARMLINK"
BRS_STATIC_DIR_ENV = "BRS_STATIC_DIR"
DAVINCI_SIP_DIR_ENV = "DAVINCI_SIP_DIR"

DEFAULT_ARMCLANG_FLAGS: Tuple[str, ...] = (
    "--target=arm-arm-none-eabi",
    "-mcpu=cortex-r52",
    "-mfpu=fp-armv8",
    "-mfloat-abi=hard",
    "-O1",
    "-ffunction-sections",
    "-fdata-sections",
    "-DBRS_COMP_LLVMHIGHTEC",
)

DEFAULT_ARMLINK_FLAGS: Tuple[str, ...] = (
    "--cpu=Cortex-R52",
    "--datacompressor=off",
    "--entry=brsStartupEntry",
    "--map",
    "--symbols",
)

STATIC_BRS_PATTERNS: Tuple[str, ...] = (
    "BrsMain*.c",
    "BrsHw*.c",
    "ARMBrsHw*.c",
    "ARMStartup*.c",
)


class SetupError(Exception):
    """Missing ADS toolchain or static source directory (not a link failure)."""


def _resolve_tool(env_name: str, program: str) -> Optional[Path]:
    raw = os.environ.get(env_name)
    if raw:
        p = Path(raw)
        return p if p.is_file() else None
    found = shutil.which(program)
    return Path(found) if found else None


def resolve_ads_tools(
    armclang: Optional[Path] = None,
    armlink: Optional[Path] = None,
) -> Tuple[Path, Path]:
    """Resolve armclang and armlink executable paths, raising ``SetupError`` when unavailable."""
    cc = Path(armclang) if armclang else _resolve_tool(ADS_ARMCLANG_ENV, "armclang")
    ld = Path(armlink) if armlink else _resolve_tool(ADS_ARMLINK_ENV, "armlink")
    if cc is None or not cc.is_file():
        raise SetupError(f"armclang not configured: set {ADS_ARMCLANG_ENV} or install ADS on PATH")
    if ld is None or not ld.is_file():
        raise SetupError(f"armlink not configured: set {ADS_ARMLINK_ENV} or install ADS on PATH")
    return cc, ld


def resolve_static_dir(static_dir: Optional[Path] = None) -> Path:
    """Resolve the read-only Vector static BrsMain/BrsHw Appl directory."""
    if static_dir is not None:
        p = Path(static_dir)
        if p.is_dir():
            return p
        raise SetupError(f"BRS static source directory does not exist: {p}")
    env_static = os.environ.get(BRS_STATIC_DIR_ENV)
    if env_static:
        p = Path(env_static)
        if p.is_dir():
            return p
        raise SetupError(f"{BRS_STATIC_DIR_ENV} is not a directory: {p}")
    env_sip = os.environ.get(DAVINCI_SIP_DIR_ENV)
    if env_sip:
        candidate = Path(env_sip) / "Applications" / "SipAddon" / "StartApplication" / "Appl"
        if candidate.is_dir():
            return candidate
    raise SetupError(
        f"Vector BRS static directory not configured: pass --static-dir or set {BRS_STATIC_DIR_ENV} / {DAVINCI_SIP_DIR_ENV}"
    )


def is_ads_available(
    armclang: Optional[Path] = None,
    armlink: Optional[Path] = None,
) -> Tuple[bool, str]:
    """Return ``(True, '')`` only when both armclang and armlink exist and execute cleanly."""
    try:
        cc, ld = resolve_ads_tools(armclang, armlink)
    except SetupError as exc:
        return False, str(exc)

    for label, exe in (("armclang", cc), ("armlink", ld)):
        try:
            res = subprocess.run([str(exe), "--version"], capture_output=True, text=True, timeout=15)
        except OSError as exc:
            return False, f"{label} failed to execute: {exc}"
        if res.returncode != 0:
            detail = (res.stderr or res.stdout or "").strip().splitlines()
            first = detail[0] if detail else f"exit code {res.returncode}"
            return False, f"{label} unusable ({first})"
    return True, ""


def build_armclang_command(
    armclang: Path,
    src_file: Path,
    obj_file: Path,
    include_dirs: Sequence[Path],
    extra_flags: Sequence[str] = (),
) -> List[str]:
    """Construct the deterministic armclang compile invocation for one C file."""
    cmd = [str(armclang), *DEFAULT_ARMCLANG_FLAGS, *extra_flags]
    for inc in include_dirs:
        cmd.extend(["-I", str(inc)])
    cmd.extend(["-c", str(src_file), "-o", str(obj_file)])
    return cmd


def build_armlink_command(
    armlink: Path,
    obj_files: Sequence[Path],
    scatter_file: Path,
    steering_file: Optional[Path],
    output_axf: Path,
    map_file: Path,
    extra_flags: Sequence[str] = (),
) -> List[str]:
    """Construct the deterministic armlink command with `--datacompressor=off` and steering."""
    cmd = [
        str(armlink),
        *DEFAULT_ARMLINK_FLAGS,
        *extra_flags,
        f"--scatter={scatter_file}",
    ]
    if steering_file is not None:
        cmd.append(f"--edit={steering_file}")
    cmd.extend([f"--list={map_file}", "-o", str(output_axf)])
    cmd.extend(str(obj) for obj in obj_files)
    return cmd


def _copy_static_sources(static_appl_dir: Path, dst_root: Path) -> Tuple[Path, Path]:
    """Copy static Source/ and Include/ trees into ``dst_root`` (read-only on originals)."""
    dst_src = dst_root / "Source"
    dst_inc = dst_root / "Include"
    src_in = static_appl_dir / "Source"
    inc_in = static_appl_dir / "Include"
    if src_in.is_dir():
        shutil.copytree(src_in, dst_src)
    else:
        dst_src.mkdir(parents=True, exist_ok=True)
    if inc_in.is_dir():
        shutil.copytree(inc_in, dst_inc)
    else:
        dst_inc.mkdir(parents=True, exist_ok=True)
    return dst_src, dst_inc


def _select_brs_static_c_files(src_dir: Path) -> List[Path]:
    selected: Dict[str, Path] = {}
    for pattern in STATIC_BRS_PATTERNS:
        for path in sorted(src_dir.glob(pattern)):
            if path.is_file():
                selected[path.name] = path
    return [selected[k] for k in sorted(selected)]


def run_link_check(
    *,
    generated_files: Dict[str, str],
    scatter_text: str,
    init_result: InitTableResult,
    config: MemoryMapConfig,
    static_dir: Optional[Path] = None,
    armclang: Optional[Path] = None,
    armlink: Optional[Path] = None,
    work_dir: Optional[Path] = None,
    required_symbols: Iterable[str] = (),
) -> LinkCheckReport:
    """Copy static BRS sources to temp, compile & link with ADS, and verify the link map."""
    cc, ld = resolve_ads_tools(armclang, armlink)
    ok_ads, reason = is_ads_available(cc, ld)
    if not ok_ads:
        raise SetupError(reason)
    static_root = resolve_static_dir(static_dir)

    own_work = work_dir is None
    base_dir = Path(work_dir) if work_dir is not None else Path(tempfile.mkdtemp(prefix="brs_link_check_"))
    try:
        static_copy_dir = base_dir / "static_copy"
        gen_inc_dir = base_dir / "gen" / "include"
        gen_src_dir = base_dir / "gen" / "src"
        link_dir = base_dir / "link"
        obj_dir = base_dir / "obj"
        for d in (gen_inc_dir, gen_src_dir, link_dir, obj_dir):
            d.mkdir(parents=True, exist_ok=True)

        static_src_dir, static_inc_dir = _copy_static_sources(static_root, static_copy_dir)

        # Write generated headers, C sources, scatter file, and steering file
        gen_c_files: List[Path] = []
        steering_path: Optional[Path] = None
        for fname, content in sorted(generated_files.items()):
            if fname.endswith(".h"):
                (gen_inc_dir / fname).write_text(content, encoding="utf-8", newline="\n")
            elif fname.endswith(".c"):
                p = gen_src_dir / fname
                p.write_text(content, encoding="utf-8", newline="\n")
                gen_c_files.append(p)
            elif fname == ADS_STEERING_FILE_NAME or fname.endswith(".steer"):
                steering_path = link_dir / fname
                steering_path.write_text(content, encoding="utf-8", newline="\n")

        scatter_path = link_dir / "scatter.scat"
        scatter_path.write_text(scatter_text, encoding="utf-8", newline="\n")

        stub_src_dir, stub_inc_dir = write_stubs(
            base_dir / "stubs",
            existing_include_dirs=(gen_inc_dir, static_inc_dir),
        )
        include_dirs = [gen_inc_dir, static_inc_dir, stub_inc_dir]

        c_files = (
            _select_brs_static_c_files(static_src_dir)
            + sorted(gen_c_files)
            + sorted(stub_src_dir.glob("*.c"))
        )
        obj_files: List[Path] = []
        compile_errors: List[str] = []
        for idx, src in enumerate(c_files):
            obj = obj_dir / f"{idx:02d}_{src.stem}.o"
            cmd = build_armclang_command(cc, src, obj, include_dirs)
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode != 0:
                compile_errors.append(f"{src.name}: {(res.stderr or res.stdout).strip()[:600]}")
            else:
                obj_files.append(obj)

        if compile_errors:
            return LinkCheckReport(
                ok=False,
                notes=compile_errors,
            )

        out_axf = link_dir / "brs_check.axf"
        map_path = link_dir / "brs_check.map"
        link_cmd = build_armlink_command(ld, obj_files, scatter_path, steering_path, out_axf, map_path)
        link_res = subprocess.run(link_cmd, capture_output=True, text=True)
        map_text = map_path.read_text(encoding="utf-8", errors="replace") if map_path.is_file() else ""
        parsed = parse_armlink_map(map_text, linker_output=link_res.stderr + "\n" + link_res.stdout)

        report = verify_link_map(parsed, init_result, config, required_symbols=list(required_symbols))
        report.map_path = str(map_path) if map_path.is_file() else None
        if link_res.returncode != 0:
            report.ok = False
            report.notes.append(f"armlink exited with code {link_res.returncode}: {(link_res.stderr or link_res.stdout).strip()[:600]}")
        return report
    finally:
        if own_work:
            shutil.rmtree(base_dir, ignore_errors=True)

