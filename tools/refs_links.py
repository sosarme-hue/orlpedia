# Añade enlaces DOI y búsqueda PubMed a las referencias de «## Fuentes» que no tienen enlace.
import re, sys, glob, urllib.parse
DOI = re.compile(r'(?<![\[/])\bdoi:\s*(10\.\d{4,9}/[^\s\]\)]+?)(\.?)(\s|$)', re.I)
def fix_line(l):
    if not re.match(r'\s*\d+\.\s', l): return l
    if 'doi.org/' in l or 'pubmed.ncbi' in l: return l
    if DOI.search(l):
        return DOI.sub(lambda m: f'doi:[{m.group(1)}](https://doi.org/{m.group(1)}){m.group(2)}{m.group(3)}', l, count=1)
    if '](' in l: return l          # ya enlaza a una web
    if not re.search(r'\*[^*]+\*\.?\s*(19|20)\d\d', l): return l   # no parece artículo de revista
    body = re.sub(r'^\s*\d+\.\s*', '', l)
    parts = [p.strip() for p in re.split(r'\.\s+', body)]
    # título = la parte más larga antes de la revista en cursiva
    cand = [p for p in parts[:3] if not p.startswith('*') and len(p) > 25]
    if not cand: return l
    title = max(cand, key=len)
    q = urllib.parse.quote_plus(title[:200])
    return l.rstrip() + f' [PubMed](https://pubmed.ncbi.nlm.nih.gov/?term={q})'
n=0
for f in glob.glob('src/*/*/*.md'):
    if '/pages/' in f: continue
    t = open(f, encoding='utf-8').read()
    i = t.find('\n## Fuentes'); 
    if i < 0: i = t.find('\n## Sources')
    if i < 0: continue
    head, tail = t[:i], t[i:]
    new = '\n'.join(fix_line(l) for l in tail.split('\n'))
    if new != tail:
        n += 1
        if '--write' in sys.argv: open(f,'w',encoding='utf-8').write(head+new)
print(n, 'archivos con cambios')
