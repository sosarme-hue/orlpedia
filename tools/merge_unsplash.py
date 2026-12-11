"""Añade las fotos de Unsplash (tools/unsplash/res*.json) a src/imagenes.json y tools/remoto.json (descarga en el servidor con _img/traer.php)."""
import json, glob, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = json.load(open(f"{R}/src/imagenes.json")); rem = json.load(open(f"{R}/tools/remoto.json"))
n = 0
for f in sorted(glob.glob(f"{R}/tools/unsplash/res*.json")):
    for k, v in json.load(open(f)).items():
        if k in IMG: continue
        u = v["url"].split("&ixid=")[0] if "&ixid=" in v["url"] else v["url"]
        u = u.replace("w=1080", "w=1200")
        rem[k] = u
        IMG[k] = {"file": v["id"], "artist": v["artist"], "license": "Licencia Unsplash", "license_url": "https://unsplash.com/license",
                  "page": v["page"], "desc": v.get("desc") or "", "via": "unsplash", "source": "Unsplash", "remoto": True}
        n += 1
json.dump(rem, open(f"{R}/tools/remoto.json", "w"), indent=0, sort_keys=True)
json.dump(IMG, open(f"{R}/src/imagenes.json", "w"), ensure_ascii=False, indent=1, sort_keys=True)
print("unsplash", n, "total", len(IMG))
