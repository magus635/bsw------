"""Report retained static files and the dependencies actually read by builds."""
import csv
import hashlib
from collections import Counter
from pathlib import Path


def main():
    with Path('docs/static-files.csv').open() as f:
        records = list(csv.DictReader(f))
    reads = {}
    for profile in ('reference', 'startup', 'integrated', 'full'):
        used = set()
        for dep in (Path('build') / profile / 'obj').glob('*.d'):
            names = dep.read_text().replace(chr(92) + chr(10), ' ').splitlines()[0].split()[1:]
            used.update(n for n in names if n.startswith(('static/', 'platform/', 'integration/', 'application/')))
        reads[profile] = used
    report = Path('reports/audit')
    report.mkdir(parents=True, exist_ok=True)
    missing, modified = [], []
    with (report / 'static-use.csv').open('w', newline='') as f:
        fields = ['path', 'role', 'compiled', 'present', 'content_matches_import', *reads]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in records:
            path = Path(row['path'])
            present = path.is_file()
            match = present and hashlib.sha256(path.read_bytes()).hexdigest() == row['sha256']
            if not present:
                missing.append(str(path))
            elif not match:
                modified.append(str(path))
            writer.writerow(dict(path=path, role=row['role'], compiled=row['compiled'],
                                 present=present, content_matches_import=match,
                                 **{p: str(path) in used for p, used in reads.items()}))
    tracked = {r['path'] for r in records}
    unexpected = set.union(*reads.values()) - tracked
    groups = Counter(r['path'].split('/')[0] for r in records)
    summary = (f'{len(records)} retained static/project files. {dict(groups)}\n'
               f'{len(missing)} missing, {len(modified)} modified since import, '
               f'{len(unexpected)} build dependencies outside the inventory.\n')
    (report / 'result.txt').write_text(summary)
    print(summary, end='')
    if missing or unexpected:
        raise SystemExit(f'Check missing files {missing[:3]} and unlisted dependencies {sorted(unexpected)[:3]}')


if __name__ == '__main__':
    main()
