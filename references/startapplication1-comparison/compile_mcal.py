"""Read-only MCAL comparison against the installed THA6206 ARM integration headers.

Default checks isolate the Can/Lin generated translation units and Mcall version
contract from unrelated new BSW and MemMap output. --versions preprocesses the
actual SDK Mcu/Port/Can/Spi driver sources, preserving their own version checks.
Neither compared project is modified. Logs are written beside this script.
"""
from pathlib import Path
import argparse
import json
import subprocess

HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parents[1]
NEW = Path('/Users/qlwang/Desktop/test1/StartApplication1/gen')
OLD = Path('/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/GenData')
INTEGRATION = WORKSPACE / 'THA6206_Integration'
SDK = Path('/Users/qlwang/Desktop/未命名文件夹/mcuapp/ThirdParty/Mcal_Tha62x/Supply/TMC_THA6_Series_MCAL_AS440_V1.2.0_release/02_code/THA6XXX_MC_AS440')
FLAGS = [
    'clang', '--target=armv8r-none-eabi', '-march=armv8-r',
    '-mcpu=cortex-r52', '-marm', '-mfpu=fp-armv8', '-mfloat-abi=hard',
    '-std=gnu99', '-Wno-unknown-pragmas', '-Wno-ignored-attributes',
    '-DBRS_PLATFORM_ARM', '-DBRS_COMP_LLVMHIGHTEC',
    '-DTHA6_THA6206', '-D__HIGHTEC__', '-ferror-limit=0',
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--versions', action='store_true')
    parser.add_argument('--module', help='Check only this MCAL module, e.g. Pwm')
    options = parser.parse_args()
    common = [SDK / 'Mcal/Code/Lin/include', SDK / 'SDK/asi/inc']
    for filename in ('includes.txt', 'full-includes.txt'):
        common.extend(INTEGRATION / line for line in
                      (INTEGRATION / 'config' / filename).read_text().splitlines())
    common.extend([
        INTEGRATION / 'reference/GenData',
        INTEGRATION / 'reference/GenData/include',
        INTEGRATION / 'reference/GenData/Components',
        OLD, OLD / 'include', OLD.parent / 'Include',
        SDK / 'DemoWorkspace/CodeProject/CommonFile/Memmap',
    ])
    modules = ['Mcu', 'Port', 'Can', 'Spi'] if options.versions else ['Can', 'Lin', 'Mcall']
    if options.module:
        modules = [options.module]
    rows = []
    for module in modules:
        for version in ['new', 'reference']:
            include = NEW / ('Resource' if module == 'Mcall' else module) / 'include'
            dirs = [include] if version == 'new' else [OLD / 'include']
            if options.versions or module == 'Mcall':
                source = SDK / 'Mcal/Code' / module / 'src' / f'{module}.c'
            else:
                source = (NEW / module / 'src' if version == 'new' else OLD / 'src') / f'{module}_PBcfg.c'
            mode = ['-E', '-o', '/dev/null'] if options.versions else ['-fsyntax-only']
            command = FLAGS + mode + [f'-I{directory}' for directory in dirs + common] + [str(source)]
            result = subprocess.run(command, text=True, capture_output=True)
            suffix = 'versions' if options.versions else 'isolated'
            logfile = HERE / f'mcal-{suffix}-{module}-{version}.log'
            logfile.write_text(result.stderr)
            errors = [line for line in result.stderr.splitlines()
                      if ': error:' in line or ': fatal error:' in line]
            rows.append({'module': module, 'version': version,
                         'exit': result.returncode, 'errors': errors,
                         'log': str(logfile), 'command': command})
            print(f'{module} {version}: exit={result.returncode}, errors={len(errors)}')
            for line in errors:
                print(line)
    output = (f'mcal-{options.module}-checks.json' if options.module else
              'mcal-version-checks.json' if options.versions else 'mcal-critical-checks.json')
    (HERE / output).write_text(
        json.dumps(rows, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
