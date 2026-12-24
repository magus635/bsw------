"""Tests for scientific-notation literal parsing and arithmetic in EB template engine."""
import pytest

from autosar_configurator.generator.eb.context import ContextStack
from autosar_configurator.generator.eb.renderer import Renderer
from autosar_configurator.generator.eb.symbol_table import ConfigurationNode, SymbolTable
from autosar_configurator.generator.eb.xpath_engine import XPathEngine


def _make_renderer():
    r = Renderer(strict=False)
    root = ConfigurationNode(short_name="Pwm", node_type="module", path="/Pwm")
    ch = ConfigurationNode(short_name="Positive_U", node_type="container", path="/Pwm/Positive_U")
    ch.add_child(
        ConfigurationNode(
            short_name="PwmPeriodDefault",
            node_type="parameter",
            path="/Pwm/Positive_U/PwmPeriodDefault",
            value=5.001e-05,
            param_type="FLOAT",
        )
    )
    ch.add_child(
        ConfigurationNode(
            short_name="ClockFreq",
            node_type="parameter",
            path="/Pwm/Positive_U/ClockFreq",
            value=1.0e8,
            param_type="FLOAT",
        )
    )
    root.add_child(ch)
    r.symbol_table.register_module("Pwm", root)
    return r


@pytest.mark.parametrize(
    "template,expected",
    [
        ('[!"5.001e-05"!]', "5.001E-5"),
        ('[!"5.001E-5"!]', "5.001E-5"),
        ('[!"1.0E8 * 5.001e-05"!]', "5001.0"),
        ('[!"num:i(1.0E8 * 5.001e-05)"!]', "5001"),
        ('[!"num:i(1.0E+8 * 5.001E-05)"!]', "5001"),
        ('[!"1e-5 + 2e-5"!]', "3.0E-5"),
        ('[!"5.001e-05 = 0.00005001"!]', "true"),
        ('[!"1.0E8 * -5.001e-05"!]', "-5001.0"),
        ('[!"-5.001e-05"!]', "-5.001E-5"),
        (
            '[!SELECT "Positive_U"!][!VAR "p" = "./PwmPeriodDefault"!]'
            '[!VAR "f" = "./ClockFreq"!][!"num:i($f * $p)"!][!ENDSELECT!]',
            "5001",
        ),
    ],
)
def test_renderer_scientific_notation(template, expected):
    r = _make_renderer()
    assert r.render(template, module_name="Pwm") == expected


def test_renderer_unary_minus_still_works():
    r = _make_renderer()
    assert r.render('[!VAR "x" = "5"!][!"-$x"!]', module_name="Pwm") == "-5.0"


def test_xpath_predicates_with_scientific_notation():
    st = SymbolTable()
    root = ConfigurationNode(short_name="Pwm", node_type="module", path="/Pwm")
    ch1 = ConfigurationNode(short_name="Ch1", node_type="container", path="/Pwm/Ch1")
    ch1.add_child(
        ConfigurationNode(
            short_name="Period",
            node_type="parameter",
            path="/Pwm/Ch1/Period",
            value=5.001e-05,
            param_type="FLOAT",
        )
    )
    ch2 = ConfigurationNode(short_name="Ch2", node_type="container", path="/Pwm/Ch2")
    ch2.add_child(
        ConfigurationNode(
            short_name="Period",
            node_type="parameter",
            path="/Pwm/Ch2/Period",
            value=1.0e-06,
            param_type="FLOAT",
        )
    )
    root.add_child(ch1)
    root.add_child(ch2)
    st.register_module("Pwm", root)

    cs = ContextStack(root)
    xp = XPathEngine(st, cs)

    res_eq = xp.evaluate("*[Period = 5.001e-05]", return_node=True)
    assert res_eq.short_name == "Ch1" if not isinstance(res_eq, list) else [n.short_name for n in res_eq] == ["Ch1"]

    res_mul = xp.evaluate("*[Period * 1e8 > 5000]", return_node=True)
    assert res_mul.short_name == "Ch1" if not isinstance(res_mul, list) else [n.short_name for n in res_mul] == ["Ch1"]

    assert xp.evaluate("5.001e-05") == pytest.approx(5.001e-05, rel=1e-12)
    assert xp.evaluate("1.0E+8") == pytest.approx(1.0e8, rel=1e-12)
