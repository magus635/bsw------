"""ADS compile/link verification tool for generated vBRS + vLinkGen outputs."""
from .checker import (
    ADS_ARMCLANG_ENV,
    ADS_ARMLINK_ENV,
    BRS_STATIC_DIR_ENV,
    SetupError,
    build_armclang_command,
    build_armlink_command,
    is_ads_available,
    run_link_check,
)
from .map_parser import (
    ExecutionRegionInfo,
    LinkCheckFinding,
    LinkCheckReport,
    ParsedLinkMap,
    SymbolInfo,
    parse_armlink_map,
    parse_undefined_symbols,
    verify_link_map,
)

__all__ = [
    "ADS_ARMCLANG_ENV",
    "ADS_ARMLINK_ENV",
    "BRS_STATIC_DIR_ENV",
    "ExecutionRegionInfo",
    "LinkCheckFinding",
    "LinkCheckReport",
    "ParsedLinkMap",
    "SetupError",
    "SymbolInfo",
    "build_armclang_command",
    "build_armlink_command",
    "is_ads_available",
    "parse_armlink_map",
    "parse_undefined_symbols",
    "run_link_check",
    "verify_link_map",
]

