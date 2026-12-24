"""Look things up in the survey's paper library (read-only on the database).
  paper.py show ID [ID...]        title, authors, year, journal, links, abstract
  paper.py text ID                full text if it can be had for free; prints the path of a saved .txt file
  paper.py find TOPIC 'REGEX'     screened papers whose title or abstract matches (TOPIC may be 'any')
  paper.py cites ID               screened papers that cite it, and screened papers it cites
  paper.py pmid PMID / doi DOI    library ID for an identifier, if it is in the library
"""
import sys, re, sqlite3, os, subprocess, urllib.request, html
B = os.path.dirname(os.path.abspath(__file__)); T = '/tmp/vision-survey-fulltext'; os.makedirs(T, exist_ok=True)
db = sqlite3.connect(f'file:{B}/survey.db?mode=ro', uri=True, timeout=60); db.row_factory = sqlite3.Row
def get(u):
    r = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (compatible; literature-survey-script/1.0)'})
    with urllib.request.urlopen(r, timeout=60) as f: return f.read(40_000_000), f.headers.get('Content-Type', '')
strip = lambda s: re.sub(r'[ \t]+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style|ref-list)\b.*?</\1>', ' ', re.sub(r'</(p|title|sec|td|tr|div|h\d)>', '\n', s)))))
def line(w, ab=False):
    l = f"[{w['id']}] {w['title']} | {(w['authors'] or '')[:160]} | {w['year']} | {w['journal'] or ''} | " + ' '.join(x for x in (w['pmid'] and 'PMID:' + w['pmid'], w['doi'] and 'https://doi.org/' + w['doi'], w['pmcid'], w['eric']) if x)
    return l + (f"\n    {w['abstract'] or '(no abstract in library)'}" if ab else '')
def one(i):
    w = db.execute('select * from works where id=?', (i,)).fetchone()
    if not w: sys.exit(f'no such ID {i}')
    return w
def text(i):
    w = one(i); out = f'{T}/{i}.txt'
    if os.path.exists(out): return out
    tries = []
    if w['pmcid']: tries.append(('xml', f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&retmode=xml&id={w['pmcid'].replace('PMC', '')}"))
    if w['oa_url']: tries.append(('any', w['oa_url']))
    for kind, u in tries:
        try: data, ct = get(u)
        except Exception as e: print('  failed', u, e); continue
        if data[:5] == b'%PDF-' or b'%PDF-' in data[:1024]:
            pdf = f'{T}/{i}.pdf'; open(pdf, 'wb').write(data)
            subprocess.run(['gs', '-q', '-dNOPAUSE', '-dBATCH', '-dSAFER', '-sDEVICE=txtwrite', f'-sOutputFile={out}.tmp', pdf], timeout=180)
            s = open(out + '.tmp', errors='replace').read() if os.path.exists(out + '.tmp') else ''
        else: s = strip(data.decode('utf-8', 'replace'))
        if kind == 'xml' and 'does not allow downloading' in s: continue
        if len(s) > 6000: open(out, 'w').write(s); return out
        print('  too little text at', u, '(scanned pages or a landing page)')
    sys.exit('no free full text reached; use the abstract, or search the web for an author copy')
if __name__ == '__main__':
    c, a = (sys.argv + ['', ''])[1], sys.argv[2:]
    if c == 'show': print('\n'.join(line(one(i), True) for i in a))
    elif c == 'text': p = text(a[0]); print(p, os.path.getsize(p), 'bytes')
    elif c == 'find':
        rx = re.compile(a[1], re.I)
        for w in db.execute("select w.*, s.score sc, s.topics tp from works w join screen s on s.work=w.id where s.score>0 order by s.score desc, w.year"):
            if (a[0] == 'any' or a[0] in (w['tp'] or '')) and rx.search((w['title'] or '') + ' ' + (w['abstract'] or '')): print(f"{w['sc']} {line(w)}")
    elif c == 'cites':
        w = one(a[0]); rf = set((w['refs'] or '').split())
        for x in db.execute("select w.*, s.score sc from works w join screen s on s.work=w.id where s.score>0"):
            if x['oaid'] and x['oaid'] in rf: print('CITES   ', line(x))
            if w['oaid'] and w['oaid'] in (x['refs'] or '').split(): print('CITED BY', line(x))
    elif c in ('pmid', 'doi'):
        for w in db.execute(f'select * from works where {c}=?', (a[0].lower(),)): print(line(w))
    else: print(__doc__)
