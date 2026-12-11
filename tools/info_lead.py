"""Para las claves sin candidata: imagen principal del artículo de Wikipedia (en, por lotes) y,
si no, búsqueda en Commons. Añade candidatas a override.json y vuelve a lanzar info_remoto."""
import json, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch_imgs as F
m = json.load(open(os.path.join(F.ROOT, "tools", "img_missing.json")))
modo = sys.argv[1] if len(sys.argv) > 1 else "lead"
OVP = os.path.join(F.ROOT, "tools", "override.json")
nuevo = {}
if modo == "lead":
    tit = {F.IMGS[k][0]: k for k in m if F.IMGS.get(k, ("",))[0]}
    ts = list(tit)
    for i in range(0, len(ts), 50):
        q = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "titles": "|".join(ts[i:i+50]),
            "prop": "pageimages", "piprop": "name", "format": "json", "redirects": 1})
        d = F.get(q) or {}
        back = {}
        for n in d.get("query", {}).get("normalized", []) + d.get("query", {}).get("redirects", []):
            back[n["to"]] = back.get(n["from"], n["from"])
        for p in d.get("query", {}).get("pages", {}).values():
            if p.get("pageimage"):
                t = p["title"]; o = t
                while o in back and o not in tit: o = back[o]
                if o in tit: nuevo[tit[o]] = [p["pageimage"].replace("_", " ")]
else:
    for k in m:
        q = F.IMGS.get(k, ("", k))[1]
        r = F.search(q)
        if r: nuevo[k] = r[:4]
        print(k, len(r), flush=True)
OV = json.load(open(OVP))
for k, v in nuevo.items(): OV[k] = OV.get(k, []) + [x for x in v if x not in OV.get(k, [])]
json.dump(OV, open(OVP, "w"), ensure_ascii=False, indent=1, sort_keys=True)
print(modo, "candidatas para", len(nuevo))
