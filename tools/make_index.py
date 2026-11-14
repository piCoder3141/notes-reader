#!/usr/bin/env python3
"""Writes notes/index.json, the list of notes the reader app syncs.

The deploy workflow runs this on every push. You can also run it by hand:
    python3 tools/make_index.py
"""
import hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', 'notes'))
EXT = ('.md', '.markdown', '.mdown', '.mkd', '.txt', '.html', '.htm', '.xhtml')

items = []
if os.path.isdir(ROOT):
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if not d.startswith('.'))
        for name in sorted(filenames):
            if name.startswith('.') or not name.lower().endswith(EXT):
                continue
            path = os.path.join(dirpath, name)
            with open(path, 'rb') as fh:
                data = fh.read()
            items.append({
                'path': os.path.relpath(path, ROOT).replace(os.sep, '/'),
                'sha': hashlib.sha1(data).hexdigest(),
                'size': len(data),
            })

os.makedirs(ROOT, exist_ok=True)
with open(os.path.join(ROOT, 'index.json'), 'w', encoding='utf-8') as fh:
    json.dump({'version': 1, 'notes': items}, fh, indent=1, ensure_ascii=False)
    fh.write('\n')
print('indexed %d notes' % len(items))
