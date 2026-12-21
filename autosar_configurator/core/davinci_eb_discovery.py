"""Read-only discovery of adjacent EB MCAL inputs for DaVinci .dpa joint import."""
from dataclasses import dataclass, field
from pathlib import Path
import re
from typing import Dict, List, Optional, Set

from . import eb_import
from .config_manager import EpcFileScanner


_MCAL_EXCLUDE_RE = re.compile(r"^\s*MCAL_EXCLUDE_([A-Za-z0-9_]+)\s*=\s*([01])\b")

# Canonical casing map for common MCAL modules in Makefile.project.part.defines
_CANONICAL_MCAL_NAMES = {
    "ADC": "Adc",
    "CAN": "Can",
    "CRC": "Crc",
    "CRY": "Cry",
    "DIO": "Dio",
    "DMA": "Dma",
    "DSADC": "Dsadc",
    "EEP": "Eep",
    "ETH": "Eth",
    "FEE": "Fee",
    "FLS": "Fls",
    "GPT": "Gpt",
    "ICU": "Icu",
    "INTC": "Intc",
    "LIN": "Lin",
    "MCALL": "Mcall",
    "MCU": "Mcu",
    "OCU": "Ocu",
    "PORT": "Port",
    "PWM": "Pwm",
    "SPI": "Spi",
    "UART": "Uart",
    "WDG": "Wdg",
}


@dataclass
class DiscoveredModuleRow:
    """One module entry in the read-only DaVinci + EB joint import summary."""

    module: str
    in_davinci: bool = False
    in_eb_plugins: bool = False
    in_eb_values: bool = False
    eb_value_files: List[str] = field(default_factory=list)
    variant_hint: Optional[str] = None
    build_enabled: Optional[bool] = None
    default_selected: bool = False
    action_label: str = "-"


@dataclass
class JointImportDiscovery:
    """Result of read-only scanning for a DaVinci .dpa and its adjacent EB inputs."""

    dpa_path: Path
    sip_root: Optional[Path] = None
    chip_name: Optional[str] = None
    eb_plugins_candidates: List[Path] = field(default_factory=list)
    eb_values_candidates: List[Path] = field(default_factory=list)
    selected_eb_plugins_dir: Optional[Path] = None
    selected_eb_values_dir: Optional[Path] = None
    makefile_enabled_mcals: Optional[Set[str]] = None
    davinci_modules: Set[str] = field(default_factory=set)
    modules: List[DiscoveredModuleRow] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)


def parse_makefile_enabled_mcals(dpa_dir: Path) -> Optional[Set[str]]:
    """Parse ``MCAL_EXCLUDE_<MOD> = 0`` from ``Appl/Makefile.project.part.defines``.

    Returns ``None`` if the file does not exist or cannot be read.
    """
    candidates = [
        dpa_dir / "Appl" / "Makefile.project.part.defines",
        dpa_dir / "Makefile.project.part.defines",
    ]
    mk_file = next((p for p in candidates if p.is_file()), None)
    if mk_file is None:
        return None
    try:
        text = mk_file.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    enabled: Set[str] = set()
    for line in text.splitlines():
        stripped = line.split("#", 1)[0].strip()
        if not stripped:
            continue
        m = _MCAL_EXCLUDE_RE.match(stripped)
        if not m:
            continue
        raw_name = m.group(1).upper()
        if raw_name == "SDK":
            continue
        canon = _CANONICAL_MCAL_NAMES.get(raw_name, raw_name.title())
        if m.group(2) == "0":
            enabled.add(canon)
        else:
            enabled.discard(canon)
    return enabled


def discover_eb_plugin_candidates(sip_root: Optional[Path]) -> List[Path]:
    """Locate EB Tresos plugin directories under ``<sip_root>/ThirdParty`` without mutating."""
    if sip_root is None or not sip_root.is_dir():
        return []
    found: List[Path] = []
    seen: Set[Path] = set()

    def _add(path: Path) -> None:
        resolved = path.resolve()
        if resolved not in seen:
            seen.add(resolved)
            found.append(path)

    third_party = sip_root / "ThirdParty"
    if third_party.is_dir():
        for plugins_dir in sorted(third_party.rglob("EbPlugins/eclipse/plugins")):
            if plugins_dir.is_dir():
                _add(plugins_dir)
        if not found:
            for eb_root in sorted(third_party.glob("*")):
                if eb_root.is_dir():
                    try:
                        disc = eb_import.discover_plugins_dirs(eb_root)
                    except OSError:
                        continue
                    for cand in disc.candidates:
                        _add(cand)
    else:
        try:
            disc = eb_import.discover_plugins_dirs(sip_root)
            for cand in disc.candidates:
                _add(cand)
        except OSError:
            pass
    return found


def discover_eb_value_candidates(dpa_dir: Path) -> List[Path]:
    """Locate adjacent EB Tresos project value directories (e.g. ``TresosMcalProject/<Chip>``)."""
    if not dpa_dir.is_dir():
        return []
    found: List[Path] = []
    tresos_root = dpa_dir / "TresosMcalProject"
    if tresos_root.is_dir():
        for child in sorted(tresos_root.iterdir()):
            if not child.is_dir() or child.name.startswith("."):
                continue
            has_epc = any((child / "Generation" / "output").glob("*.epc")) if (child / "Generation" / "output").is_dir() else False
            has_xdm = any((child / "config").glob("*.xdm")) if (child / "config").is_dir() else False
            has_top_epc = any(child.glob("*.epc"))
            if has_epc or has_xdm or has_top_epc:
                found.append(child)
    return found


def discover_davinci_eb_inputs(
    dpa_path: Path,
    *,
    sip_root: Optional[Path] = None,
    eb_plugins_dir: Optional[Path] = None,
    eb_values_dir: Optional[Path] = None,
) -> JointImportDiscovery:
    """Read-only discovery combining a DaVinci .dpa, adjacent EB dirs, and Makefile hints."""
    from .davinci_importer import DaVinciProject

    dpa_path = Path(dpa_path)
    dpa_dir = dpa_path.parent
    dv = DaVinciProject.from_file(dpa_path)
    eff_sip = Path(sip_root) if sip_root is not None else dv.sip_root

    plugin_cands = discover_eb_plugin_candidates(eff_sip)
    value_cands = discover_eb_value_candidates(dpa_dir)

    chosen_plugins = Path(eb_plugins_dir) if eb_plugins_dir is not None else (plugin_cands[0] if len(plugin_cands) == 1 else None)
    chosen_values = Path(eb_values_dir) if eb_values_dir is not None else (value_cands[0] if len(value_cands) == 1 else None)

    warnings: List[str] = []
    if eb_plugins_dir is None and len(plugin_cands) > 1:
        warnings.append("发现多个 EB 插件目录，请在界面中选择")
    if eb_values_dir is None and len(value_cands) > 1:
        warnings.append("发现多个 EB 值目录，请在界面中选择")

    enabled_mcals = parse_makefile_enabled_mcals(dpa_dir)
    davinci_mods = set(dv.active_modules)

    eb_plugin_mods: Set[str] = set()
    if chosen_plugins is not None and chosen_plugins.is_dir():
        try:
            disc = eb_import.discover_plugins_dirs(chosen_plugins)
            root_to_survey = disc.candidates[0] if len(disc.candidates) == 1 else chosen_plugins
            survey = eb_import.survey_plugins(root_to_survey)
            excluded = set(survey.exclude)
            for pkg in survey.packages:
                if pkg.root.name not in excluded:
                    eb_plugin_mods.add(pkg.manifest.module)
        except Exception as exc:
            warnings.append(f"扫描 EB 插件目录失败 ({chosen_plugins}): {exc}")

    eb_value_files: Dict[str, List[str]] = {}
    if chosen_values is not None and chosen_values.is_dir():
        try:
            cands = EpcFileScanner.discover_value_candidates(chosen_values, dv.derivative_name, warnings)
            for cand in cands:
                mod = (
                    getattr(cand, "short_name", None)
                    or getattr(cand, "module_name", None)
                    or getattr(cand, "module", None)
                )
                fpath = getattr(cand, "file", None) or getattr(cand, "path", None)
                if not mod:
                    continue
                label = fpath.name if isinstance(fpath, Path) else str(fpath)
                bucket = eb_value_files.setdefault(mod, [])
                if label not in bucket:
                    bucket.append(label)
        except Exception as exc:
            warnings.append(f"扫描 EB 值目录失败 ({chosen_values}): {exc}")

    all_mods = sorted(eb_plugin_mods | set(eb_value_files.keys()) | (enabled_mcals or set()))
    rows: List[DiscoveredModuleRow] = []
    for mod in all_mods:
        in_dv = mod in davinci_mods
        in_plug = mod in eb_plugin_mods
        vfiles = sorted(eb_value_files.get(mod, []))
        in_val = bool(vfiles)
        b_enabled: Optional[bool] = None
        if enabled_mcals is not None:
            b_enabled = mod in enabled_mcals
            default_sel = in_plug and b_enabled and in_val
        else:
            default_sel = (not in_dv) and in_plug and in_val
        if in_plug and in_val:
            action = "替换 DaVinci" if in_dv else "新增"
        elif in_plug and not in_val:
            action = "仅定义"
        else:
            action = "-"
        rows.append(
            DiscoveredModuleRow(
                module=mod,
                in_davinci=in_dv,
                in_eb_plugins=in_plug,
                in_eb_values=in_val,
                eb_value_files=vfiles,
                variant_hint=dv.module_definitions.get(mod),
                build_enabled=b_enabled,
                default_selected=default_sel,
                action_label=action,
            )
        )

    return JointImportDiscovery(
        dpa_path=dpa_path,
        sip_root=eff_sip,
        chip_name=dv.derivative_name,
        eb_plugins_candidates=plugin_cands,
        eb_values_candidates=value_cands,
        selected_eb_plugins_dir=chosen_plugins,
        selected_eb_values_dir=chosen_values,
        makefile_enabled_mcals=enabled_mcals,
        davinci_modules=davinci_mods,
        modules=rows,
        warnings=warnings,
    )
