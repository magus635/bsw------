
import unittest
from autosar_configurator.generator.eb_template_engine import EBTemplateEngine

class TestEBTemplateEngine(unittest.TestCase):
    def setUp(self):
        self.engine = EBTemplateEngine(strict=False)
        self.context = {
            'foo': 'bar',
            'num': 10,
            'items': ['A', 'B', 'C']
        }


    def test_basic_output(self):
        # Use unquoted or $ for variable
        template = r'Value: [!foo!]'
        result = self.engine.render(template, self.context)
        self.assertEqual(result, 'Value: bar')

    def test_literal_output(self):
        template = r'Hello [!"World"!]!'
        result = self.engine.render(template, self.context)
        self.assertEqual(result, 'Hello World!')

    def test_conditional_true(self):
        # Unquoted variable for condition
        template = r'[!IF foo!][!foo!][!ENDIF!]'
        result = self.engine.render(template, self.context)
        self.assertEqual(result, 'bar')

    def test_conditional_false(self):
        # Unquoted variable for condition
        template = r'[!IF missing!][!foo!][!ELSE!]default[!ENDIF!]'
        result = self.engine.render(template, self.context)
        self.assertEqual(result, 'default')

    def test_var_definition(self):
        # Use $ to access var
        template = r'[!VAR "myVar" = "123"!][!$myVar!]'
        result = self.engine.render(template, self.context)
        self.assertEqual(result, '123.0')    # EB: the XPath number 123 is a Double

    def test_loop(self):
        template = r'[!LOOP items!]-[!.!]-[!ENDLOOP!]'
        result = self.engine.render(template, self.context)
        self.assertEqual(result, '-A--B--C-')


    def test_nested_loop(self):
        ctx = {'matrix': [['1'], ['2']]}
        template = r'[!LOOP matrix!]([!LOOP .!][!.!][!ENDLOOP!])[!ENDLOOP!]'
        result = self.engine.render(template, ctx)
        self.assertEqual(result, '(1)(2)')

    def test_xpath_mock(self):
        from autosar_configurator.generator.eb.symbol_table import ConfigurationNode

        # Build a ConfigurationNode tree for the "Any" module
        clock_param = ConfigurationNode('Clock', 'parameter', '/Any/Mcu/Clock', 8000000, 'INTEGER')
        mcu_container = ConfigurationNode('Mcu', 'container', '/Any/Mcu')
        mcu_container.add_child(clock_param)
        any_module = ConfigurationNode('Any', 'module', '/Any')
        any_module.add_child(mcu_container)
        self.engine.renderer.symbol_table.register_module('Any', any_module)

        # Test: Full path to parameter via as:modconf
        template = r'[!node:value(as:modconf("Any")[1]/Mcu/Clock)!]'
        result = self.engine.render(template, {})
        self.assertEqual(result, '8000000')

    def test_functions(self):
        class MockNode:
            def __init__(self, name, val):
                self.short_name = name
                self.value = val
                
        node = MockNode('MyParam', '123')
        ctx = {'node': node}
        
        # Test node:name
        self.assertEqual(self.engine.render(r'[!node:name(node)!]', ctx), 'MyParam')
        # Test node:value
        self.assertEqual(self.engine.render(r'[!node:value(node)!]', ctx), '123')
        # Test num:i
        self.assertEqual(self.engine.render(r'[!num:i(node)!]', ctx), '123')

    def test_template_execution_error_location(self):
        """Template errors should capture precise file, line, and snippet."""
        from autosar_configurator.generator.eb.errors import TemplateExecutionError

        template = (
            "Line 1 text\n"
            "Line 2 text\n"
            "[!ERROR \"Intentional failure at line 3\"!]\n"
            "Line 4 text"
        )
        with self.assertRaises(TemplateExecutionError) as cm:
            self.engine.render(template, self.context, template_file="MyModule_Cfg.h.tpl")

        err = cm.exception
        self.assertEqual(err.line, 3)
        self.assertEqual(err.template_file, "MyModule_Cfg.h.tpl")
        self.assertIn("Intentional failure at line 3", str(err))

    def test_unimplemented_function_tracking(self):
        """Unimplemented function calls in non-strict mode are tracked in unimplemented_calls."""
        template = "[!unknown:unsupportedFunction(1, 2)!]"
        result = self.engine.render(template, self.context)
        self.assertIn("unknown:unsupportedFunction", self.engine.renderer._builtins.unimplemented_calls)

    def test_macro_default_parameter_values(self):
        """Omitted macro arguments evaluate their declared default expressions instead of None."""
        template = (
            '[!MACRO "Emit", "label"="", "flag"="\'false\'", "count"="2"!]'
            '[!$label!]:[!IF "$flag!=\'true\'"!]KEEP[!ELSE!]SKIP[!ENDIF!]:[!num:i($count)!];'
            '[!ENDMACRO!]'
            '[!CALL "Emit", "label"="\'A\'"!]'
            '[!CALL "Emit", "label"="\'B\'", "flag"="\'true\'", "count"="5"!]'
            '[!CALL "Emit"!]'
        )
        result = self.engine.render(template, {})
        self.assertEqual(result, "A:KEEP:2;B:SKIP:5;:KEEP:2;")


if __name__ == '__main__':
    unittest.main()

