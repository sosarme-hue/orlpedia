"""Pide a Commons los datos (licencia, autor, miniatura) de las imágenes que faltan y
prepara tools/remoto.json para que el servidor las descargue (_img/traer.php)."""
import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fetch_batch.py")).read()
exec(src.split("keys = [k for k")[0])  # define batch_info sin ejecutar descargas
keys = [k for k in F.IMGS if not os.path.exists(os.path.join(F.IMGDIR, k + ".jpg")) and not F.IMG.get(k, {}).get("remoto")]
files = sorted({f.replace("_", " ") for k in keys for f in F.OV.get(k, [])})
print(len(keys), "claves,", len(files), "archivos", flush=True)
info = {k.replace("_", " "): v for k, v in batch_info(files).items()}
RJ = os.path.join(F.ROOT, "tools", "remoto.json")
rem = json.load(open(RJ)) if os.path.exists(RJ) else {}
used = {v["file"] for k2, v in F.IMG.items() if "file" in v and (v.get("remoto") or os.path.exists(os.path.join(F.IMGDIR, k2 + ".jpg")))}
sin = []
for k in keys:
    ok = False
    for f in F.OV.get(k, []):
        f = f.replace("_", " ")
        inf = info.get(f) or info.get(f[0].upper() + f[1:])
        if inf and (inf["file"] not in used or len(F.OV.get(k, [])) == 1) and inf.get("tw"):
            w, h = inf["tw"], inf["th"]
            if w > 1200: h = round(h * 1200 / w); w = 1200
            url = inf["thumb"].split("?")[0].replace("thumb.wikimedia.org", "upload.wikimedia.org")
            if not url.startswith("https://upload.wikimedia.org/"): continue
            rem[k] = url; used.add(inf["file"])
            F.IMG[k] = {"file": inf["file"], "artist": inf["artist"], "license": inf["license"], "license_url": inf["license_url"],
                        "page": inf["page"], "desc": inf["desc"], "via": "list", "w": w, "h": h, "remoto": True}
            ok = True; break
    if not ok: sin.append(k)
json.dump(rem, open(RJ, "w"), indent=0, sort_keys=True)
json.dump(F.IMG, open(F.JS, "w"), ensure_ascii=False, indent=1, sort_keys=True)
json.dump(sin, open(os.path.join(F.ROOT, "tools", "img_missing.json"), "w"))
print("remotas", len(rem), "sin candidata", len(sin))
