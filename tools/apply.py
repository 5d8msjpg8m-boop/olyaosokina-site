import json, glob, os, sys
from typo import typograph

DONE = 'patches/applied.txt'
done = set(open(DONE).read().split()) if os.path.exists(DONE) else set()
for p in sorted(glob.glob('patches/*.json')):
    n = os.path.basename(p)
    if n in done:
        continue
    spec = json.load(open(p, encoding='utf-8'))
    for e in spec['edits']:
        f = os.path.join('site', e.get('file', 'index.html'))
        s = open(f, encoding='utf-8').read()
        if 'insert_before' in e:
            k = e['insert_before']
            if k not in s:
                sys.exit(f'{n}: anchor not found: {k[:80]}')
            i = s.index(k)
            s = s[:i] + e['text'] + s[i:]
        elif 'write' in e:
            s = e['write']
        elif e.get('typograph'):
            s = typograph(s)
        else:
            old = e['old']
            c = s.count(old)
            want = e.get('count', 1)
            if c != want:
                sys.exit(f'{n}: expected {want} match(es), got {c}: {old[:80]}')
            s = s.replace(old, e['new'])
        open(f, 'w', encoding='utf-8').write(s)
    done.add(n)
    print('applied', n)
open(DONE, 'w').write('\n'.join(sorted(done)) + '\n')
