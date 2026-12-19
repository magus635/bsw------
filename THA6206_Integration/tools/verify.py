"""Check the actual compiler dependencies, ARM link and THA6206 startup layout."""
import csv
from collections import Counter
from pathlib import Path
import hashlib
import struct
import subprocess
import sys

from stage import STARTUP

profile, status, cross = sys.argv[1:]
build = Path('build') / profile
report = Path('reports') / profile
elf = build / 'TestSuit.elf'
obj = build / 'obj'


def fail(message):
    raise SystemExit(f'{profile}: {message}')


def summarize():
    errors = Counter()
    warnings = []
    for path in sorted(obj.glob('*.o.log')):
        for line in path.read_text(errors='replace').splitlines():
            if 'error: ' in line:
                errors[line.split('error: ', 1)[1]] += 1
            if 'warning: ' in line:
                warnings.append(line)
    (report / 'warnings.txt').write_text(''.join(w+'\n' for w in warnings))
    (report / 'errors.txt').write_text(''.join(f'{n:4d}  {msg}\n' for msg,n in errors.most_common()))
    print(f'{profile}: {len(warnings)} warnings, {sum(errors.values())} compiler errors. See {report}/')
    if status != '0':
        (report / 'result.txt').write_text('FAIL — compilation or link failed. Do not use earlier artifacts.\n')
        for message, count in errors.most_common(5):
            print(f'  {count} x {message}')
        fail('build failed')


def verify():
    sources = (build / 'sources.mk').read_text().splitlines()[0].split()[2:]
    inputs = set()
    for source in sources:
        dep = (obj / (Path(source).stem+'.d')).read_text().replace('\\\n', ' ')
        names = dep.splitlines()[0].split()[1:]
        if not names or names[0] != source:
            fail(f'wrong compile input for {source}: {names[:1]}')
        for name in names:
            if '/GenData/' in name:
                if not name.startswith(str(build / 'GenData')+'/'):
                    fail(f'configuration leaked from another build: {name}')
                inputs.add(name[len(str(build / 'GenData'))+1:].lower())
    with (report / 'origins.csv').open() as f:
        records = list(csv.DictReader(f))
    used = [r for r in records if r['GenData'].lower() in inputs]
    generated = [r for r in used if r['input'].startswith('gen/')]
    if len(used) != len(inputs):
        fail('a GenData input is outside the manifest')
    if profile in ('startup','integrated') and not STARTUP.issubset({r['GenData'] for r in generated}):
        fail('missing generated startup files')
    if profile == 'full' and len(used) != len(generated):
        fail('full must not use reference configuration')
    with (report / 'used.csv').open('w',newline='') as f:
        rows = csv.DictWriter(f, fieldnames=['GenData','input','sha256'])
        rows.writeheader()
        rows.writerows(used)
    header = elf.read_bytes()[:52]
    if header[:6] != b'\x7fELF\x01\x01' or struct.unpack_from('<H',header,18)[0] != 40:
        fail('expected a 32-bit little-endian ARM ELF')
    entry = struct.unpack_from('<I',header,24)[0]
    if entry != 0x08000100:
        fail(f'wrong entry: {entry:#x}')
    table = subprocess.check_output([cross+'nm','-n',str(elf)],text=True)
    symbols = {}
    for row in table.splitlines():
        fields = row.split()
        if len(fields)==2 and fields[0]=='U':
            fail(f'unresolved symbol {fields[1]}')
        if len(fields)==3:
            symbols[fields[2]] = int(fields[0],16)
    fixed = dict(brsStartupEntryHyp=0x08000000, intvect_CoreExceptions=entry,
                 brsStartupEntry=0x08000140, Brs_ApplicationEntry=0x08000940)
    for name, addr in fixed.items():
        if symbols.get(name) != addr:
            fail(f'{name} should be at {addr:#x}')
    required = list(fixed) + ['Brs_PreMainStartup','BrsMain_CoreConfig','vLinkGen_Init_One_GroupsSet',
                            'main','EcuM_Init','EcuM_AL_DriverInitOne','EcuM_StartOS',
                            'Os_Api_StartOS','EcuM_StartupTwo','Rte_Start','Rdc_GetAngle','Rdc_GetSpeed']
    for core in (0,1):
        stack = f'_STACK_C{core}_'
        if symbols[stack+'LIMIT'] - symbols[stack+'START'] != 1024:
            fail(f'core {core} stack size')
        required.extend([stack+'START',stack+'LIMIT'])
    missing = set(required).difference(symbols)
    if missing:
        fail(f'missing symbols: {sorted(missing)}')
    drivers = [str(obj/(n+'.o')) for n in ['Mcu','Port','Can','Spi']]
    refs = subprocess.check_output([cross+'nm','-u',*drivers],text=True)
    locks = {s for s in refs.split() if s.startswith(('SchM_Enter_','SchM_Exit_'))}
    if not locks or locks.difference(symbols):
        fail('check SchM dependencies')
    digest = hashlib.sha256(elf.with_suffix('.hex').read_bytes()).hexdigest()
    summary = (f'PASS  {profile}  ARM entry {entry:#010x}, stacks 1024 + 1024, SchM {len(locks)}\n'
               f'{len(sources)} units. Actual configuration inputs: {len(generated)} new, '
               f'{len(used)-len(generated)} reference.\n')
    addresses = ''.join(f'0x{symbols[n]:08x}  {n}\n' for n in required)
    (report/'result.txt').write_text(summary+f'HEX SHA256 {digest}\n'+addresses)
    print(summary,end='')


summarize()
verify()
