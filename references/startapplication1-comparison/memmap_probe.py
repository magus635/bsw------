"""Read-only ARM compiler probes for generated MemMap compatibility and sections."""
from pathlib import Path
import subprocess

NEW = Path('/Users/qlwang/Desktop/test1/StartApplication1/gen/MemMap/include')
REFERENCE = Path('/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/GenData')

for label, root in [('new', NEW), ('reference', REFERENCE)]:
    source = (
        '#define MCU_START_SEC_CODE_ASIL_D_GLOBAL\n'
        f'#include "{root / "Mcu_MemMap.h"}"\n'
        'void f(void) {}\n'
        '#define MCU_STOP_SEC_CODE_ASIL_D_GLOBAL\n'
        f'#include "{root / "Mcu_MemMap.h"}"\n'
    )
    result = subprocess.run(
        ['clang', '--target=arm-none-eabi', '-E', '-x', 'c', '-'],
        input=source, text=True, capture_output=True,
    )
    print(f'{label}: MCU preprocessor exit {result.returncode}')
    print(result.stderr.strip())
    for section, symbol, initializer in [
        ('VAR_SystemApplication_OsCore0_INIT_UNSPECIFIED', 'probe_core0', ' = 1'),
        ('VAR_SystemApplication_OsCore1_NOCACHE_ZERO_INIT_8BIT', 'probe_core1', ''),
    ]:
        source = (
            f'#define RTE_START_SEC_{section}\n'
            f'#include "{root / "Rte_MemMap.h"}"\n'
            f'int {symbol}{initializer};\n'
            f'#define RTE_STOP_SEC_{section}\n'
            f'#include "{root / "Rte_MemMap.h"}"\n'
        )
        result = subprocess.run(
            ['clang', '--target=arm-none-eabi', '-S', '-x', 'c', '-', '-o', '-'],
            input=source, text=True, capture_output=True,
        )
        sections = [line.strip() for line in result.stdout.splitlines() if '.section' in line]
        print(f'{label}: {section} compiler exit {result.returncode}: {sections}')
        print(result.stderr.strip())
