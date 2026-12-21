"""Read-only ECUC record comparison with exact and numeric-normalized results."""
import collections
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import xml.etree.ElementTree as ET

NEW = Path('/Users/qlwang/Desktop/test1/StartApplication1')
OLD = Path('/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication')
OUT = Path(__file__).resolve().parent

def local(element):
    return element.tag.rsplit('}', 1)[-1]

def records(path, normalize_numbers=False):
    root = ET.parse(path).getroot()
    result = collections.Counter()
    def child_text(element, tag):
        return next((x.text or '' for x in element if local(x) == tag), '')
    def visit(element, container):
        kind = local(element)
        if kind == 'ECUC-CONTAINER-VALUE':
            container += '/' + child_text(element, 'SHORT-NAME')
            result[('container', container, child_text(element, 'DEFINITION-REF'))] += 1
        if kind in ('ECUC-NUMERICAL-PARAM-VALUE', 'ECUC-TEXTUAL-PARAM-VALUE',
                    'ECUC-REFERENCE-VALUE', 'ECUC-FOREIGN-REFERENCE-VALUE'):
            value = child_text(element, 'VALUE') or child_text(element, 'VALUE-REF')
            if normalize_numbers and kind == 'ECUC-NUMERICAL-PARAM-VALUE':
                try:
                    value = str(Decimal(value).normalize())
                except InvalidOperation:
                    pass
            result[(kind, container, child_text(element, 'DEFINITION-REF'), value)] += 1
        for child in element:
            visit(child, container)
    visit(root, '')
    return result

def main():
    rows = []
    for path in sorted((NEW / 'config').glob('*.arxml')):
        candidates = list((OLD / 'Config/ECUC').glob('StartApplication_' + path.stem + '_*_ecuc.arxml'))
        row = {'module': path.stem, 'new_file': str(path),
               'reference_candidates': [str(x) for x in candidates]}
        counts = collections.Counter(local(x) for x in ET.parse(path).getroot().iter())
        row.update(new_containers=counts['ECUC-CONTAINER-VALUE'],
                   new_parameters=counts['ECUC-NUMERICAL-PARAM-VALUE'] + counts['ECUC-TEXTUAL-PARAM-VALUE'],
                   new_references=counts['ECUC-REFERENCE-VALUE'])
        if len(candidates) == 1:
            a, b = records(path), records(candidates[0])
            na, nb = records(path, True), records(candidates[0], True)
            row.update(new_records=sum(a.values()), reference_records=sum(b.values()),
                       added=list((a-b).elements()), removed=list((b-a).elements()),
                       normalized_added=list((na-nb).elements()), normalized_removed=list((nb-na).elements()))
        rows.append(row)
    (OUT / 'config-comparison.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n')
    comparable = [x for x in rows if 'added' in x]
    print('comparable modules:', len(comparable))
    print('exactly equal:', sum(not (x['added'] or x['removed']) for x in comparable))
    print('equal after numeric normalization:', sum(not (x['normalized_added'] or x['normalized_removed']) for x in comparable))
    for row in comparable:
        if row['normalized_added'] or row['normalized_removed']:
            print(row['module'], 'added', len(row['normalized_added']), 'removed', len(row['normalized_removed']),
                  'sample', row['normalized_added'][:2], row['normalized_removed'][:2])
    dpa = json.loads((NEW / 'StartApplication1.dpa').read_text())
    summary = {'selected_chip': dpa.get('selected_chip'), 'derivative_uuid': dpa.get('derivative_uuid'),
               'modules': [{'name': x['name'], 'origin': x.get('origin'), 'config_path': x.get('config_path')} for x in dpa['modules']],
               'without_gen_files': [x['name'] for x in dpa['modules'] if not any((NEW/'gen'/x['name']).rglob('*.*'))]}
    (OUT / 'project-summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
    print('registered modules', len(dpa['modules']), 'without generated files', summary['without_gen_files'])

if __name__ == '__main__':
    main()
