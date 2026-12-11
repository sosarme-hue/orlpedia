import json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
inf = json.load(open(f"{D}/info.json")); art = json.load(open(f"{D}/art.json"))
cand = json.load(open(f"{D}/candidatas.json")) if os.path.exists(f"{D}/candidatas.json") else {}
titles = {l.split("|")[9].strip(): l.split("|")[6] for l in open(f"{D}/../../CATALOGO.txt") if not l.startswith("#") and l.count("|") >= 9}
lines = [l.rstrip("\n").split("|") for l in open(f"{D}/" + (sys.argv[3] if len(sys.argv) > 3 else "consultas.txt")) if l.strip()]
BAD = re.compile(r"(map|logo|flag|icon|chart|graph|diagram|signature|firma|coat of arms|stamp|poster|text|table|scheme|schema|infographic|mortality|prevalence|deaths|DALY|incidence|world)", re.I)
out = []
used = {l.split("\t")[1].strip() for l in open(f"{D}/picks.tsv") if "\t" in l}
done = {l.split("\t")[0] for l in open(f"{D}/picks.tsv") if "\t" in l} | {l.split("\t")[0] for l in open(f"{D}/unsplash.tsv") if "\t" in l and not l.startswith("#")}
a, b = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, 9999)
for n, (k, w, q) in enumerate(lines):
    if not a <= n < b or k in done: continue
    fs = []
    for t in w.split(","):
        for f in art.get(t.strip(), []):
            if f not in fs: fs.append(f)
    for f in cand.get(k, {}).get("files", []):
        if f not in fs: fs.append(f)
    out.append(f"## {n} {k} — {titles.get(k,'')}")
    for f in fs[:40]:
        r = inf.get(f)
        if not r or not r["ok"] or BAD.search(f) or f in used: continue
        out.append(f"   {f} [{r['W']}] {r['desc'][:60]}")
print("\n".join(out))
