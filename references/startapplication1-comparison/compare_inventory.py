"""Read-only generated-file comparison; artifacts stay in this directory."""
import collections
import csv
import difflib
import hashlib
import json
from pathlib import Path
import re

NEW = Path('/Users/qlwang/Desktop/test1/StartApplication1/gen')
OLD = Path('/Users/qlwang/Desktop/未命名文件夹/mcuapp/Applications/SipAddon/StartApplication/Appl/GenData')
OUT = Path(__file__).resolve().parent
TOKEN = re.compile(r""""(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|/\*.*?\*/|//[^\n]*|(?:[A-Za-z_$][\w$]*)|(?:\d+(?:\.\d*)?(?:[eEpP][+-]?\d+)?[\w]*)|(?:>>=|<<=|\.\.\.|->|\+\+|--|&&|\|\||<=|>=|==|!=|<<|>>|\+=|-=|\*=|/=|%=|&=|\|=|\^=|##)|[^\s]""", re.S)

def tokens(data):
    return [x for x in TOKEN.findall(data.decode('utf-8', errors='replace')) if not x.startswith(('/*', '//'))]

def files(root):
    return sorted(p for p in root.rglob('*') if p.is_file() and p.name != '.DS_Store')

def main():
    new_files, old_files = files(NEW), files(OLD)
    old_by_name = collections.defaultdict(list)
    new_by_name = collections.defaultdict(list)
    for p in old_files:
        old_by_name[p.name].append(p)
    for p in new_files:
        new_by_name[p.name].append(p)
    rows = []
    counts = collections.Counter()
    modules = collections.defaultdict(collections.Counter)
    for p in new_files:
        module = p.relative_to(NEW).parts[0]
        candidates = old_by_name.get(p.name, [])
        old_path, old_sha256, ratio = '', '', ''
        data = p.read_bytes()
        if not candidates:
            status = 'new_only'
        elif len(candidates) != 1:
            status = 'ambiguous'
        else:
            q = candidates[0]
            old_path = str(q.relative_to(OLD))
            baseline = q.read_bytes()
            old_sha256 = hashlib.sha256(baseline).hexdigest()
            if data == baseline:
                status = 'byte_equal'
                ratio = 1.0
            elif p.suffix.lower() in ('.c', '.h', '.s', '.asm'):
                a, b = tokens(data), tokens(baseline)
                if a == b:
                    status, ratio = 'c_tokens_equal', 1.0
                else:
                    status = 'c_tokens_differ'
                    ratio = round(difflib.SequenceMatcher(None, a, b, autojunk=False).ratio(), 6) if max(len(a), len(b)) < 30000 else ''
            else:
                status = 'text_differ'
        rows.append({'module':module, 'new':str(p.relative_to(NEW)), 'old':old_path, 'status':status, 'new_bytes':len(data), 'token_similarity':ratio, 'new_sha256':hashlib.sha256(data).hexdigest(), 'old_sha256':old_sha256})
        counts[status] += 1
        modules[module][status] += 1
    missing = [str(p.relative_to(OLD)) for p in old_files if p.name not in new_by_name]
    summary = {'new_root':str(NEW), 'reference_root':str(OLD), 'new_total':len(new_files), 'reference_total':len(old_files), 'status_counts':dict(counts), 'modules':{k:dict(v) for k,v in sorted(modules.items())}, 'reference_only':missing, 'duplicate_new_names':{k:[str(p.relative_to(NEW)) for p in v] for k,v in new_by_name.items() if len(v)>1}, 'duplicate_reference_names':{k:[str(p.relative_to(OLD)) for p in v] for k,v in old_by_name.items() if len(v)>1}}
    with (OUT/'file-comparison.csv').open('w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    (OUT/'inventory-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:summary[k] for k in ('new_total','reference_total','status_counts','modules','reference_only','duplicate_new_names','duplicate_reference_names')},ensure_ascii=False,indent=2))

if __name__ == '__main__':
    main()
