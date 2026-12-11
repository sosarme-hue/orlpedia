"""Busca en Commons candidatas para las claves sin imagen (tools/img_missing.json) y las añade a remoto.json."""
import json, os, sys, time, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fetch_batch.py")).read()
exec(src.split("keys = [k for k")[0])
miss = json.load(open(os.path.join(F.ROOT, "tools", "img_missing.json")))
RJ = os.path.join(F.ROOT, "tools", "remoto.json"); rem = json.load(open(RJ))
used = {v.get("file") for v in F.IMG.values()}
cand = {}
for k in miss:
    wiki, q = F.IMGS.get(k, ("", k))
    l = F.lead(wiki) if wiki else None
    fs = ([l] if l else []) + ([] if os.environ.get("SOLO_LEAD") else (F.search(q) if q else []))
    cand[k] = fs
    print(k, fs[:3], flush=True)
    time.sleep(1)
allf = sorted({f for v in cand.values() for f in v})
info = {k.replace("_", " "): v for k, v in batch_info(allf).items()}
sin = []
for k, fs in cand.items():
    ok = False
    for f in fs:
        inf = info.get(f.replace("_", " "))
        if inf and inf["file"] not in used and inf.get("tw") and inf["thumb"].startswith(("https://upload.wikimedia.org/", "https://thumb.wikimedia.org/")):
            w, h = inf["tw"], inf["th"]
            if w > 1200: h = round(h * 1200 / w); w = 1200
            rem[k] = inf["thumb"].split("?")[0].replace("thumb.wikimedia.org", "upload.wikimedia.org"); used.add(inf["file"])
            F.IMG[k] = {"file": inf["file"], "artist": inf["artist"], "license": inf["license"], "license_url": inf["license_url"],
                        "page": inf["page"], "desc": inf["desc"], "via": "search", "w": w, "h": h, "remoto": True}
            ok = True; break
    if not ok: sin.append(k)
json.dump(rem, open(RJ, "w"), indent=0, sort_keys=True)
json.dump(F.IMG, open(F.JS, "w"), ensure_ascii=False, indent=1, sort_keys=True)
json.dump(sin, open(os.path.join(F.ROOT, "tools", "img_missing.json"), "w"))
print("remotas", len(rem), "sin", len(sin))
