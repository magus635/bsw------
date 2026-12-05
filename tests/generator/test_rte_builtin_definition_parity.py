"""Built-in ``Rte_bswmd.arxml`` versus the MICROSAR definition (add-rte-builtin-definition-parity).

Set ``RTE_VENDOR_BSWMD`` to a MICROSAR ``Rte_bswmd.arxml``; the check is skipped when it is absent.
"""

import os
from pathlib import Path

import pytest

from autosar_configurator.generator.rte.bootstrap import builtin_rte_bswmd_path
from tests.generator.rte_def_parity import load_definition

# Differences that are deliberate, each with the reason.
_ALLOWED_EXTRA_LITERALS = {
    "/RteGeneration/RteOptimizationMode": ({"NONE"}, "built-in keeps NONE to switch optimization off"),
}

_ALLOWED_DESTINATION = {
    "/RteBswModuleInstance/RteBswModuleConfigurationRef": (
        "ECUC-MODULE-CONFIGURATION-VALUES",
        "built-in uses the AUTOSAR 4.2.2 meta-class name instead of the vendor spelling",
    ),
}


def _vendor_path() -> Path:
    raw = os.environ.get("RTE_VENDOR_BSWMD", "")
    if not raw or not Path(raw).is_file():
        pytest.skip("RTE_VENDOR_BSWMD not set or file missing")
    return Path(raw)


def _numeric_equal(a: str, b: str) -> bool:
    try:
        return float(a or 0) == float(b or 0)
    except ValueError:
        return a == b


def test_builtin_definition_matches_vendor_structure():
    vendor = load_definition(_vendor_path())
    builtin = load_definition(builtin_rte_bswmd_path())
    problems = []

    for key in sorted(set(vendor) - set(builtin)):
        problems.append(f"missing in built-in: {key}")
    for key in sorted(set(builtin) - set(vendor)):
        problems.append(f"only in built-in (not allowlisted): {key}")

    for key in sorted(set(vendor) & set(builtin)):
        b, v = builtin[key], vendor[key]
        kind_b, (low_b, up_b), min_b, max_b, def_b, lit_b, dest_b = b
        kind_v, (low_v, up_v), min_v, max_v, def_v, lit_v, dest_v = v
        if kind_b != kind_v:
            problems.append(f"{key}: kind {kind_b} != {kind_v}")
        # The built-in relaxes lower bounds to 0 so partially configured projects validate.
        if int(low_b) > int(low_v):
            problems.append(f"{key}: lower multiplicity {low_b} > {low_v}")
        if up_b != up_v:
            problems.append(f"{key}: upper multiplicity {up_b} != {up_v}")
        if not (_numeric_equal(min_b, min_v) and _numeric_equal(max_b, max_v) and _numeric_equal(def_b, def_v)):
            if (min_b, max_b, def_b) != (min_v, max_v, def_v):
                problems.append(f"{key}: range/default {(min_b, max_b, def_b)} != {(min_v, max_v, def_v)}")
        extra_b, extra_v = set(lit_b) - set(lit_v), set(lit_v) - set(lit_b)
        allowed, _ = _ALLOWED_EXTRA_LITERALS.get(key, (set(), ""))
        if extra_v or extra_b - allowed:
            problems.append(f"{key}: literals differ (+{sorted(extra_b - allowed)} -{sorted(extra_v)})")
        if dest_b != dest_v and _ALLOWED_DESTINATION.get(key, ("", ""))[0] != dest_b:
            problems.append(f"{key}: destination {dest_b!r} != {dest_v!r}")

    assert problems == [], "\n".join(problems)
