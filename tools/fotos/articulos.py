"""Reúne las imágenes de los artículos de Wikipedia (en) de consultas.txt (columna 2, separados por comas)
y sus metadatos de Commons (licencia, autor). Guarda art.json e info.json. Pocas peticiones (lotes de 50)."""
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import candidatas as C
D = C.D
lines = [l.rstrip("\n").split("|") for l in open(os.path.join(D, "consultas.txt")) if l.strip()]
titles = sorted({t.strip() for _, w, _ in lines for t in w.split(",") if t.strip()})
AJ = os.path.join(D, "art.json"); IJ = os.path.join(D, "info.json")
art = json.load(open(AJ)) if os.path.exists(AJ) else {}
todo = [t for t in titles if t not in art]
print(len(titles), "artículos;", len(todo), "por consultar", flush=True)
for i in range(0, len(todo), 50):
    chunk = todo[i:i+50]; cont = {}
    res = {t: [] for t in chunk}
    while True:
        d = C.get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(dict({"action": "query", "titles": "|".join(chunk), "prop": "images", "imlimit": "max", "format": "json", "redirects": 1}, **cont)))
        q = d.get("query", {}); back = {}
        for n in q.get("normalized", []) + q.get("redirects", []): back[n["to"]] = back.get(n["from"], n["from"])
        for p in q.get("pages", {}).values():
            orig = back.get(p["title"], p["title"])
            for im in p.get("images", []):
                f = im["title"].split(":", 1)[1]
                if re.search(r"\.(jpe?g|png|tiff?)$", f, re.I) and f not in res.setdefault(orig, []):
                    res[orig].append(f)
        if "continue" in d: cont = d["continue"]
        else: break
    art.update(res)
    json.dump(art, open(AJ, "w"), ensure_ascii=False, indent=0)
    print("art", i, sum(len(v) for v in res.values()), flush=True)
inf = json.load(open(IJ)) if os.path.exists(IJ) else {}
allf = sorted({f for v in art.values() for f in v} - set(inf))
print("info de", len(allf), flush=True)
for i in range(0, len(allf), 500):
    inf.update(C.info(allf[i:i+500]))
    json.dump(inf, open(IJ, "w"), ensure_ascii=False, indent=0)
print("hecho", len(inf))
