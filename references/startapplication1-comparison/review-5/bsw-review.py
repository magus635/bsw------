import argparse
import concurrent.futures
import hashlib
import json
import re
import shlex
import shutil
import subprocess
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent
FROZEN = ROOT / 'frozen-input'
R4 = ROOT.parent / 'review-4'
REFERENCE = Path('/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication')
MODULES = ('Com', 'CanIf', 'PduR', 'ComM', 'CanTp', 'CanSM', 'CanTrcv', 'Dcm', 'Det', 'BswM', 'Nm', 'CanNm')
LEXER = re.compile(r'''"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|/\*.*?\*/|//[^\n]*|[A-Za-z_][A-Za-z_0-9]*|(?:\d[\w.]*|\.\d[\w.]*)|>>=|<<=|->|\+\+|--|&&|\|\||==|!=|<=|>=|<<|>>|\+=|-=|\*=|/=|%=|&=|\|=|\^=|##|\S''', re.S)
READ_HASHES = {}


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def read(file):
    READ_HASHES[str(file)] = digest(file)
    return file.read_text(errors='replace')


def tokens(text):
    return [match.group() for match in LEXER.finditer(text) if not match.group().startswith(('/*', '//'))]


def save(name, data):
    (ROOT / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def differences(current, previous):
    return [{'key': key, 'before': previous.get(key), 'after': current.get(key)}
            for key in sorted(current.keys() | previous.keys()) if current.get(key) != previous.get(key)]


def configuration(file):
    tree = ET.fromstring(read(file))
    for element in tree.iter():
        element.tag = element.tag.split('}')[-1]
    values = defaultdict(list)
    containers = []

    def visit(element, ancestry):
        if element.tag in ('ECUC-MODULE-CONFIGURATION-VALUES', 'ECUC-CONTAINER-VALUE'):
            ancestry = ancestry + (element.findtext('SHORT-NAME') or '',)
            if element.tag == 'ECUC-CONTAINER-VALUE':
                containers.append({'path': '/'.join(ancestry), 'definition': element.findtext('DEFINITION-REF')})
        if element.tag in ('ECUC-NUMERICAL-PARAM-VALUE', 'ECUC-TEXTUAL-PARAM-VALUE', 'ECUC-REFERENCE-VALUE'):
            definition = element.findtext('DEFINITION-REF') or ''
            value = element.findtext('VALUE') if element.tag != 'ECUC-REFERENCE-VALUE' else element.findtext('VALUE-REF')
            values['/'.join(ancestry + (definition.split('/')[-1],))].append(value)
        for child in element:
            visit(child, ancestry)

    visit(tree, ())
    return {'values': dict(values), 'containers': containers,
            'entry_count': sum(len(items) for items in values.values()),
            'container_counts': dict(Counter((item['definition'] or '').split('/')[-1] for item in containers))}


def compare():
    assert tokens('const char *text="/* preserved */"; /* removed */') == ['const', 'char', '*', 'text', '=', '"/* preserved */"', ';']
    code = []
    config = []
    for module in MODULES:
        for file in sorted((FROZEN / 'gen' / module).rglob('*')):
            if file.suffix not in ('.c', '.h'):
                continue
            relative = file.relative_to(FROZEN)
            current = tokens(read(file))
            previous = R4 / 'frozen-input' / relative
            reference = REFERENCE / 'Appl/GenData' / file.name
            if not reference.exists():
                candidates = list((REFERENCE / 'Appl/GenData').rglob(file.name))
                reference = candidates[0] if len(candidates) == 1 else reference
            item = {'module': module, 'source': str(relative), 'sha256': digest(file),
                    'reference': str(reference) if reference.exists() else None,
                    'reference_status': 'new_only', 'r4_status': 'new_only'}
            if reference.exists():
                old = tokens(read(reference))
                item['reference_status'] = 'tokens_equal' if current == old else 'tokens_different'
                item['reference_sha256'] = digest(reference)
                if current != old:
                    import difflib
                    item['reference_diff'] = list(difflib.unified_diff(old, current, fromfile='reference tokens', tofile='R5 tokens', n=4))
            if previous.exists():
                old = tokens(read(previous))
                item['r4_status'] = 'tokens_equal' if current == old else 'tokens_different'
                item['r4_sha256'] = digest(previous)
                if current != old:
                    import difflib
                    item['r4_diff'] = list(difflib.unified_diff(old, current, fromfile='R4 tokens', tofile='R5 tokens', n=3))
            code.append(item)
        file = FROZEN / 'config' / (module + '.arxml')
        current_config = configuration(file)
        previous_config = configuration(R4 / 'frozen-input/config' / file.name)
        references = list((REFERENCE / 'Config/ECUC').glob('StartApplication_' + module + '_*_ecuc.arxml'))
        item = {'module': module, 'source': str(file), **current_config,
                'r4_changes': differences(current_config['values'], previous_config['values'])}
        if len(references) == 1:
            reference_config = configuration(references[0])
            item.update(reference=str(references[0]), reference_entry_count=reference_config['entry_count'],
                        reference_changes=differences(current_config['values'], reference_config['values']))
        config.append(item)
    summary = {module: dict(Counter(item['reference_status'] for item in code if item['module'] == module)) for module in MODULES}
    save('bsw-code-comparison.json', {'frozen_root': str(FROZEN), 'summary': summary, 'files': code})
    save('bsw-config-comparison.json', config)
    save('bsw-read-inputs.json', READ_HASHES)
    print('CODE', json.dumps(summary, ensure_ascii=False))
    print('R4 changed files', [item['source'] for item in code if item['r4_status'] != 'tokens_equal'])
    print('CONFIG', [(item['module'], item['entry_count'], len(item.get('reference_changes', [])), len(item['r4_changes'])) for item in config])


def verify(profile):
    logs = ROOT / 'logs'
    logs.mkdir(exist_ok=True)
    manifest = json.loads((ROOT / 'frozen-manifest.json').read_text())
    before = {name: digest(FROZEN / name) for name in manifest['files']}
    r4_checks = json.loads((R4 / 'bsw-frozen-verification.json').read_text())['checks']
    base = r4_checks[0]['command']
    flags = [arg for arg in base[1:] if not arg.startswith('-I') and arg != '-fsyntax-only' and arg != base[-1]]
    fallback = [arg for arg in base if arg.startswith('-I') and '/review-4/' not in arg]
    compiler = shutil.which('clang')
    sources = sorted(file for module in MODULES for file in (FROZEN / 'gen' / module / 'src').glob('*.c'))

    def compile_one(source):
        module = source.relative_to(FROZEN / 'gen').parts[0]
        selected = MODULES if profile == 'combined' else (module,)
        includes = ['-I' + str(FROZEN / 'gen' / name / 'include') for name in selected]
        if module == 'CanNm' and profile != 'combined':
            includes.append('-I' + str(FROZEN / 'gen/Nm/include'))
        if profile == 'combined':
            includes += ['-I' + str(FROZEN / 'gen/EcuC/include'), '-I' + str(FROZEN / 'gen/MemMap/include')]
        includes += fallback
        if profile != 'combined':
            includes.append('-I' + str(FROZEN / 'gen/MemMap/include'))
        stem = 'bsw-' + profile + '-' + source.stem
        object_file = logs / (stem + '.o')
        dependency_file = logs / (stem + '.d')
        command = [compiler, *flags, *includes, '-c', str(source), '-o', str(object_file), '-MD', '-MF', str(dependency_file)]
        result = subprocess.run(command, capture_output=True, text=True, timeout=90)
        log_file = logs / (stem + '.log')
        log_file.write_text('$ ' + shlex.join(command) + '\n' + result.stdout + result.stderr + '\nexit=' + str(result.returncode) + '\n')
        dependencies = []
        if dependency_file.exists():
            text = dependency_file.read_text().replace('\\\n', '')
            dependencies = shlex.split(text.split(':', 1)[1])
        external_headers = {name: digest(Path(name)) for name in dependencies if Path(name).is_file() and not Path(name).is_relative_to(FROZEN)}
        frozen_dependencies = [str(Path(name).relative_to(FROZEN)) for name in dependencies if Path(name).is_relative_to(FROZEN)]
        object_description = None
        if result.returncode == 0:
            object_description = subprocess.run(['/usr/bin/file', str(object_file)], capture_output=True, text=True).stdout.strip()
        return {'source': str(source), 'module': module, 'profile': profile, 'exit': result.returncode,
                'errors': [line for line in result.stderr.splitlines() if 'error:' in line],
                'warnings': [line for line in result.stderr.splitlines() if 'warning:' in line],
                'command': command, 'log': str(log_file.relative_to(ROOT)),
                'object': str(object_file.relative_to(ROOT)) if result.returncode == 0 else None,
                'object_description': object_description, 'source_in_dependencies': str(source) in dependencies,
                'frozen_dependencies': frozen_dependencies, 'external_dependency_sha256': external_headers}

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        checks = list(pool.map(compile_one, sources))
    after = {name: digest(FROZEN / name) for name in manifest['files']}
    save('bsw-arm-' + profile + '.json', {'checked_at': datetime.now().astimezone().isoformat(),
         'frozen_root': str(FROZEN), 'profile': profile,
         'compiler_version': subprocess.run([compiler, '--version'], capture_output=True, text=True).stdout,
         'checks': checks, 'total': len(checks), 'passed': sum(item['exit'] == 0 for item in checks),
         'inputs_unchanged': before == after, 'matches_frozen_manifest': before == manifest['files'],
         'input_sha256': before,
         'boundary': 'ARM Cortex-R52 ELF对象编译；非链接/非上板运行。isolated仅当前模块使用R5配置；combined十二模块及EcuC/MemMap使用R5，其他配置参考隔离。'})
    print(profile, 'passed', sum(item['exit'] == 0 for item in checks), '/', len(checks))
    for item in checks:
        if item['exit']:
            print(item['source'], '\n' + '\n'.join(item['errors'][:4]))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=('compare', 'isolated', 'combined'))
    arguments = parser.parse_args()
    if arguments.mode == 'compare':
        compare()
    else:
        verify(arguments.mode)
