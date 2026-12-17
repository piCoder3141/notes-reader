#!/usr/bin/env python3
"""Checks the CFA notes before a commit: HTML, allowed markup, LaTeX, word counts, worked numbers.

    pip install html5lib numpy scipy statsmodels   (and Node, for KaTeX)
    python3 tools/cfa/check_notes.py
    python3 tools/cfa/check_notes.py --catalog     also rewrites notes/cfa-l1/catalog.json

LaTeX is compiled with the app's own katex.min.js, with errors fatal.
"""
import glob, json, os, re, subprocess, sys
import html5lib

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
ROOT = os.path.join(REPO, 'notes', 'cfa-l1')
ALLOWED = set('article h1 h2 h3 p ul ol li dl dt dd strong em code details summary table thead tbody '
              'tr th td blockquote footer a svg'.split())
ATTRS = {'article': {'data-topic', 'data-level', 'data-module'}, 'a': {'href'}, 'blockquote': {'data-note'}, 'ol': {'start'}}
MATH = re.compile(r'\\\((.+?)\\\)|\\\[(.+?)\\\]', re.S)
errors = []


def bad(path, msg):
    errors.append('%s: %s' % (os.path.relpath(path, ROOT), msg))


def text_of(el):
    return ''.join(el.itertext())


files = sorted(glob.glob(os.path.join(ROOT, '*', '*.html')))
exprs, rows = [], []
for path in files:
    src = open(path, encoding='utf-8').read()
    parser = html5lib.HTMLParser(namespaceHTMLElements=False)
    frag = parser.parseFragment(src)
    for pos, code, _ in parser.errors:
        bad(path, 'HTML parse error %s at %s' % (code, pos))
    arts = [c for c in frag if c.tag == 'article']
    if len(arts) != 1:
        bad(path, 'needs exactly one <article>')
        continue
    art = arts[0]
    for el in art.iter():
        if not isinstance(el.tag, str):
            continue
        if el.tag not in ALLOWED:
            bad(path, 'tag not allowed: ' + el.tag)
        for a in el.attrib:
            if a not in ATTRS.get(el.tag, set()):
                bad(path, 'attribute not allowed: %s on %s' % (a, el.tag))
    h1 = art.findall('.//h1')
    if len(h1) != 1:
        bad(path, 'needs exactly one h1 (the app uses it as the title)')
    elif len(text_of(h1[0])) > 30:
        bad(path, 'title longer than 30 characters is cut off in the library')
    if len(art.findall('.//details')) not in (4, 5, 6):
        bad(path, 'recall check needs 4 to 6 questions')
    if art.find('footer') is None:
        bad(path, 'no footer')
    # every formula must sit inside one text node, or the app will not find it
    nodes = []
    for el in art.iter():
        nodes += [el.text or ''] + ([el.tail or ''] if el is not art else [])
    for t in nodes:
        rest = MATH.sub(' ', t)
        if re.search(r'\\[()\[\]]', rest):
            bad(path, 'formula split across tags: ' + rest.strip()[:60])
        if '$' in rest or '\\' in rest:
            bad(path, 'stray $ or backslash: ' + rest.strip()[:60])
        if 'qquad' in t:
            bad(path, 'put one formula on each line (no \\qquad)')
        for m in MATH.finditer(t):
            exprs.append({'f': os.path.relpath(path, ROOT), 'tex': (m.group(1) or m.group(2)).strip(),
                          'd': m.group(2) is not None})
    body = art
    foot = text_of(art.find('footer'))
    words = len(MATH.sub(' x ', text_of(body).replace(foot, ' ')).split())
    # target is roughly 800-1500; each formula counts as one word, so calculation-heavy notes run lower
    if not 650 <= words <= 1500:
        bad(path, 'word count %d is outside 650-1500' % words)
    rows.append({'topic': art.get('data-topic'), 'module': int(art.get('data-module')),
                 'title': text_of(h1[0]), 'path': 'cfa-l1/' + os.path.relpath(path, ROOT).replace(os.sep, '/'),
                 'words': words, 'verify_flags': text_of(art).count('Verify against the official curriculum'),
                 'status': 'draft - awaiting review'})

js = r'''
const katex=require(process.argv[1]);let s='';process.stdin.on('data',d=>s+=d).on('end',()=>{
 const out=[];for(const e of JSON.parse(s)){try{katex.renderToString(e.tex,{displayMode:e.d,throwOnError:true,strict:'error',trust:false})}
 catch(x){out.push(e.f+': '+x.message+' IN '+e.tex)}}
 console.log(JSON.stringify({v:katex.version,bad:out}))});'''
res = json.loads(subprocess.run(['node', '-e', js, os.path.join(REPO, 'katex.min.js')],
                                input=json.dumps(exprs), capture_output=True, text=True, check=True).stdout)
errors += ['LaTeX: ' + b for b in res['bad']]

sys.path.insert(0, HERE)
import equations
n_eq = 0
for x in exprs:
    probs = equations.check(x['tex'])
    n_eq += bool(re.search(r'\d.*=.*\d', x['tex'])) and '_' not in x['tex']
    errors += ['arithmetic: %s: %s IN %s' % (x['f'], q, x['tex']) for q in probs]
import numbers_quant
n_claims, fails = numbers_quant.run(ROOT)
errors += fails

# later topics: every calculated number is stored with the expression that produced it
import finlib
for jpath in sorted(glob.glob(os.path.join(HERE, 'numbers', '*.json'))):
    folder = os.path.basename(jpath)[:-5]
    for slug, rec in json.load(open(jpath, encoding='utf-8')).items():
        env = {a: getattr(finlib, a) for a in dir(finlib) if a[0] != '_'}
        for line in rec['setup']:
            exec(line, env)
        npath = os.path.join(ROOT, folder, slug + '.html')
        src = open(npath, encoding='utf-8').read()
        for expr, spec, shown in rec['items']:
            n_claims += 1
            v = eval(expr, env)
            now = format(v, spec) if spec else str(v)
            plain = shown.replace('\\%', '%').replace('{,}', ',').replace('−', '-')
            if now.lstrip('-') != plain.lstrip('-') or shown not in src:
                bad(npath, 'number %s: shown %s, recomputed %s' % (expr, shown, now))

print('%d notes, %d formulas (KaTeX %s), %d recomputed numbers, %d printed equations checked' % (len(files), len(exprs), res['v'], n_claims, n_eq))
for r in rows:
    print('  %5d words  %d flags  %s' % (r['words'], r['verify_flags'], r['title']))
if '--catalog' in sys.argv and not errors:
    with open(os.path.join(ROOT, 'catalog.json'), 'w', encoding='utf-8') as fh:
        json.dump({'version': 1, 'notes': rows}, fh, indent=1, ensure_ascii=False)
        fh.write('\n')
print('OK' if not errors else 'FAILED\n' + '\n'.join(errors))
sys.exit(1 if errors else 0)
