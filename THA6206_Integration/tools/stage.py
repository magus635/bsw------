"""Materialize profiles from local snapshots. No source tree is edited."""
import argparse
import csv
import hashlib
from pathlib import Path

REFERENCE = Path('reference/GenData')
PROFILES = ('reference', 'startup', 'integrated', 'full')
STARTUP = {'vBrsCfg.h', 'vBrs_Lcfg.h', 'vBrs_Lcfg.c',
           'vLinkGen_Cfg.h', 'vLinkGen_Lcfg.h', 'vLinkGen_Lcfg.c'}


def write_if_changed(path, data):
    if not path.exists() or path.read_bytes() != data:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def stage(profile):
    out = Path('build') / profile
    dest = out / 'GenData'
    refs = {p.relative_to(REFERENCE): p for p in sorted(REFERENCE.rglob('*')) if p.is_file()}
    by_name = {}
    for rel in refs:
        if rel.suffix.lower() in ('.c','.h','.asm','.ld'):
            by_name.setdefault(rel.name.lower(), []).append(rel)
    current = {} if profile == 'full' else refs.copy()
    selected = []
    if profile in ('startup', 'integrated'):
        selected = [Path(x) for x in Path('config/integrated.txt').read_text().splitlines()]
        if profile == 'startup':
            selected = [p for p in selected if p.name in STARTUP]
            if {p.name for p in selected} != STARTUP:
                raise SystemExit('Incomplete startup file list')
    elif profile == 'full':
        selected = [p for p in sorted(Path('gen').rglob('*'))
                    if p.is_file() and p.suffix in ('.c', '.asm', '.ld', '.h')]
    seen = set()
    for src in selected:
        if not src.is_file() or src.parts[0] != 'gen' or '..' in src.parts:
            raise SystemExit(f'Missing or invalid input: {src}')
        if profile == 'full':
            # Preserve module boundaries. Flattening headers changes quote-include priority.
            rel = src.relative_to('gen')
        else:
            matches = by_name.get(src.name.lower(), [])
            if len(matches) != 1:
                raise SystemExit(f'Expected one GenData destination for {src}, got {matches}')
            rel = matches[0]
        if rel.as_posix().lower() in seen:
            raise SystemExit(f'Duplicate generated file: {rel}')
        seen.add(rel.as_posix().lower())
        current[rel] = src
    dest.mkdir(parents=True, exist_ok=True)
    # Stale headers can silently hide a missing module on the next build.
    old = {p.relative_to(dest) for p in dest.rglob('*') if p.is_file() and p.name != '.DS_Store'}
    if old - current.keys():
        raise SystemExit(f'Unexpected files under {dest}; move it aside and rebuild: {sorted(old-current.keys())[:3]}')
    report = Path('reports') / profile
    report.mkdir(parents=True, exist_ok=True)
    with (report / 'origins.csv').open('w', newline='') as f:
        rows = csv.writer(f)
        rows.writerow(('GenData', 'input', 'sha256'))
        for rel, src in sorted(current.items()):
            data = src.read_bytes()
            write_if_changed(dest / rel, data)
            rows.writerow((rel, src, hashlib.sha256(data).hexdigest()))
    sources = Path('config/sources.txt').read_text().splitlines()
    missing = []
    if profile == 'full':
        names = {p.name.lower() for p in selected}
        missing = [s for s in sources if s.startswith('GenData/') and Path(s).name.lower() not in names]
        # Use the generated callout instead of compiling both implementations.
        sources = [s for s in sources if not s.startswith('GenData/') and
                   not (s.endswith('/BswM_Callout_Stubs.c') and 'bswm_callout_stubs.c' in names)]
        sources += ['GenData/'+str(rel) for rel in current if rel.suffix in ('.c','.asm')]
    write_if_changed(report / 'missing-sources.txt', ''.join(s+'\n' for s in missing).encode())
    print(f'{profile}: {len(selected)} generated, {len(current)-len(selected)} reference files -> {dest}')
    source_list = [str(out / s) if s.startswith('GenData/') else s for s in sources]
    for s in source_list:
        if not Path(s).is_file():
            raise SystemExit(f'Missing build input: {s}')
    if len({Path(s).stem.lower() for s in source_list}) != len(source_list):
        raise SystemExit('Ambiguous object names in source list')
    inc = sorted({str(dest / rel.parent) for rel in current if rel.suffix == '.h'})
    lines = ['SOURCES := '+' '.join(source_list), 'GEN_INCLUDES := '+' '.join(inc)]
    write_if_changed(out / 'sources.mk', ('\n'.join(lines)+'\n').encode())
    write_if_changed(out / 'objects.rsp', ''.join(f'{out}/obj/{Path(s).stem}.o\n' for s in source_list).encode())
    if missing:
        print(f'{len(missing)} missing reference inputs, see {report}/missing-sources.txt')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('profile', choices=PROFILES)
    opts = parser.parse_args()
    stage(opts.profile)
