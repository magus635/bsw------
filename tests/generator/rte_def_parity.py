"""Normalize an ECUC ``Rte`` module definition into comparable records (used by the parity test)."""

from typing import Dict, Tuple

from lxml import etree

# Reference-like kinds are compared as one family: the built-in definition models
# instance references as foreign references.
_REF_TAGS = {
    "ECUC-REFERENCE-DEF": "REF",
    "ECUC-FOREIGN-REFERENCE-DEF": "REF",
    "ECUC-INSTANCE-REFERENCE-DEF": "REF",
    "ECUC-SYMBOLIC-NAME-REFERENCE-DEF": "REF",
    "ECUC-CHOICE-REFERENCE-DEF": "REF",
}


def _ln(e) -> str:
    return etree.QName(e).localname


def _text(e, tag: str) -> str:
    for c in e:
        if isinstance(c.tag, str) and _ln(c) == tag:
            return (c.text or "").strip()
    return ""


def _multiplicity(e) -> Tuple[str, str]:
    lower = _text(e, "LOWER-MULTIPLICITY") or "1"
    if _text(e, "UPPER-MULTIPLICITY-INFINITE").lower() == "true":
        return lower, "*"
    return lower, _text(e, "UPPER-MULTIPLICITY") or "1"


def _destination(it) -> str:
    """Reference destination with the MICROSAR prefix mapped onto the built-in AUTOSAR path."""
    for c in it:
        if isinstance(c.tag, str) and _ln(c) in ("DESTINATION-REF", "DESTINATION-TYPE"):
            return (c.text or "").strip().replace("/MICROSAR/", "/AUTOSAR/EcucDefs/", 1)
    return ""


def load_definition(path) -> Dict[str, Tuple]:
    """Return ``{"/Container/Sub[/Item]": record}``; items carry kind, multiplicity, range, default, literals."""
    root = etree.parse(str(path)).getroot()
    mod = next(e for e in root.iter() if isinstance(e.tag, str) and _ln(e) == "ECUC-MODULE-DEF")
    out: Dict[str, Tuple] = {}

    def walk(cont, base: str) -> None:
        for grp in cont:
            if not isinstance(grp.tag, str):
                continue
            name = _ln(grp)
            if name in ("PARAMETERS", "REFERENCES"):
                for it in grp:
                    if not isinstance(it.tag, str):
                        continue
                    kind = _REF_TAGS.get(_ln(it), _ln(it))
                    lits = ()
                    lit_el = next((c for c in it if isinstance(c.tag, str) and _ln(c) == "LITERALS"), None)
                    if lit_el is not None:
                        lits = tuple(sorted(_text(x, "SHORT-NAME") for x in lit_el))
                    out[f"{base}/{_text(it, 'SHORT-NAME')}"] = (
                        kind, _multiplicity(it), _text(it, "MIN"), _text(it, "MAX"),
                        _text(it, "DEFAULT-VALUE"), lits, _destination(it),
                    )
            elif name == "SUB-CONTAINERS":
                for sub in grp:
                    if isinstance(sub.tag, str) and _ln(sub) == "ECUC-PARAM-CONF-CONTAINER-DEF":
                        p = f"{base}/{_text(sub, 'SHORT-NAME')}"
                        out[p] = ("CONTAINER", _multiplicity(sub), "", "", "", (), "")
                        walk(sub, p)

    for cs in mod:
        if isinstance(cs.tag, str) and _ln(cs) == "CONTAINERS":
            for c in cs:
                if isinstance(c.tag, str) and _ln(c) == "ECUC-PARAM-CONF-CONTAINER-DEF":
                    p = f"/{_text(c, 'SHORT-NAME')}"
                    out[p] = ("CONTAINER", _multiplicity(c), "", "", "", (), "")
                    walk(c, p)
    return out
