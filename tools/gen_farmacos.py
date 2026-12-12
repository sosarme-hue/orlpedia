"""Busca en cada ficha los fármacos que tienen ficha en Farmacos.ai y escribe FARMA/DRUG/DRUG_EN/DRUG_EN_T en src/enlaces.py.
Uso: python3 tools/gen_farmacos.py  (tools/links/fa_pairs.json sale del sitemap de farmacos.ai)"""
import json, re, glob, os, unicodedata, collections, pprint, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FA = json.load(open(f"{R}/tools/links/fa_pairs.json"))
SKIP = set(sys.argv[1:])
def norm(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")
def body(s):
    s = re.sub(r"^---.*?---", "", s, flags=re.S)
    i = min([s.find(h) for h in ("\n## Fuentes", "\n## Sources") if h in s] or [len(s)])
    return s[:i]
# mapa slug de ficha ES -> archivo EN: usa CATALOGO
cat = {}
for l in open(f"{R}/CATALOGO.txt"):
    p = l.rstrip("\n").split("|")
    if len(p) > 6: cat[(p[0], p[3])] = (p[1], p[4])
FARMA, DRUG, DRUG_EN_T, cnt = {}, {}, {}, collections.Counter()
names_es, names_en = {}, {}
for (sec, slug), (secen, slugen) in cat.items():
    fe = glob.glob(f"{R}/src/es/{sec}/*-{slug}.md"); fn = glob.glob(f"{R}/src/en/{secen}/*-{slugen}.md")
    if not fe: continue
    tes = body(open(fe[0]).read()); nes = norm(tes)
    ten = body(open(fn[0]).read()) if fn else ""; nen = norm(ten)
    found = []
    for es, en in FA.items():
        if es in SKIP: continue
        pe = r"\b" + re.escape(es.replace("-", " ")) + r"\b"
        m = re.search(pe, nes.replace("-", " "))
        if not m: continue
        found.append((m.start(), es)); cnt[es] += 1
        if es not in names_es: names_es[es] = tes.replace("-", " ")[m.start():m.end()] if len(tes) == len(nes) else es.replace("-", " ")
        m2 = re.search(r"\b" + re.escape(en.replace("-", " ")) + r"\b", nen.replace("-", " "))
        if m2 and en not in names_en and len(ten) == len(nen): names_en[en] = ten.replace("-", " ")[m2.start():m2.end()]
    if found:
        FARMA[f"{sec}/{slug}"] = [s for _, s in sorted(found)]
cap = lambda t: t[:1].upper() + t[1:]
for es in cnt:
    DRUG[es] = cap(names_es.get(es, es.replace("-", " ")))
    DRUG_EN_T[FA[es]] = cap(names_en.get(FA[es], FA[es].replace("-", " ")))
DRUG_EN = {es: FA[es] for es in cnt}
src = open(f"{R}/src/enlaces.py").read()
for n, val in [("FARMA", FARMA), ("DRUG", DRUG), ("DRUG_EN", DRUG_EN), ("DRUG_EN_T", DRUG_EN_T)]:
    src = re.sub(rf"^{n} = .*?(?=^\w+ = |\Z)", f"{n} = " + pprint.pformat(val, width=160) + "\n", src, count=1, flags=re.S | re.M)
open(f"{R}/src/enlaces.py", "w").write(src)
print(len(FARMA), "fichas,", len(DRUG), "fármacos")
print(cnt.most_common())
