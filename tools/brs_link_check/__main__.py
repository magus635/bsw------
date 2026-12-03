"""CLI entry point: python -m tools.brs_link_check --map <file.map> | --check-ads."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Optional, Sequence

from .checker import is_ads_available
from .map_parser import parse_armlink_map


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m tools.brs_link_check",
        description="ADS compile/link and armlink map verifier for generated vBRS + vLinkGen files.",
    )
    parser.add_argument("--check-ads", action="store_true", help="Probe whether ADS armclang/armlink are usable")
    parser.add_argument("--parse-map", type=Path, help="Parse an armlink .map file and print regions/symbols summary")
    args = parser.parse_args(argv)

    if args.check_ads:
        ok, reason = is_ads_available()
        if ok:
            print("ADS toolchain ready.")
            return 0
        print(f"ADS unavailable: {reason}", file=sys.stderr)
        return 2

    if args.parse_map:
        if not args.parse_map.is_file():
            print(f"Map file not found: {args.parse_map}", file=sys.stderr)
            return 2
        parsed = parse_armlink_map(args.parse_map.read_text(encoding="utf-8", errors="replace"))
        print(
            f"Parsed {len(parsed.execution_regions)} execution regions, "
            f"{len(parsed.symbols)} symbols, {len(parsed.undefined_symbols)} undefined"
        )
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

