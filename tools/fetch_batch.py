"""Versión por lotes: consulta 50 archivos por petición a Commons, luego descarga miniaturas."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch_imgs as F
import urllib.parse

def batch_info(files):
    out = {}
    for i in range(0, len(files), 50):
        chunk = files[i:i+50]
        q = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
            "action": "query", "titles": "|".join("File:" + f for f in chunk), "prop": "imageinfo",
            "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 1280, "format": "json", "redirects": 1})
        d = F.get(q) or {}
        norm = {n["to"]: n["from"] for n in d.get("query", {}).get("normalized", [])}
        redir = {r["to"]: r["from"] for r in d.get("query", {}).get("redirects", [])}
        for p in d.get("query", {}).get("pages", {}).values():
            t = p["title"]; orig = redir.get(t, t); orig = norm.get(orig, orig)
            ii = p.get("imageinfo")
            if not ii: continue
            ii = ii[0]; m = ii.get("extmetadata", {})
            lic = F.strip(m.get("LicenseShortName", {}).get("value", ""))
            ok = F.FREE.match(lic) and "nc" not in lic.lower() and "-nd" not in lic.lower() and ii.get("width", 0) >= 640 \
                 and ii.get("mime") in ("image/jpeg", "image/png", "image/tiff", "image/svg+xml")
            if ok:
                out[orig[5:]] = {"file": t[5:], "thumb": ii.get("thumburl") or ii["url"],
                    "artist": F.strip(m.get("Artist", {}).get("value", ""))[:200] or "Wikimedia Commons",
                    "license": lic, "license_url": F.strip(m.get("LicenseUrl", {}).get("value", "")),
                    "page": ii.get("descriptionurl"), "tw": ii.get("thumbwidth") or ii.get("width"), "th": ii.get("thumbheight") or ii.get("height"), "desc": F.strip(m.get("ImageDescription", {}).get("value", ""))[:200], "via": "list"}
        print("info", i, len(out), flush=True)
    return out

keys = [k for k in F.IMGS if not os.path.exists(os.path.join(F.IMGDIR, k + ".jpg"))]
files = sorted({f.replace("_", " ") for k in keys for f in F.OV.get(k, [])})
print(len(keys), "claves,", len(files), "archivos", flush=True)
info = batch_info(files)
# normaliza claves con espacios
info = {k.replace("_", " "): v for k, v in info.items()}
used = set()
missing = []
for k in keys:
    done = False
    for f in F.OV.get(k, []):
        f = f.replace("_", " ")
        inf = info.get(f) or info.get(f[0].upper() + f[1:])
        if inf and (inf["file"] not in used or len(F.OV.get(k, [])) == 1):
            if F.save(k, inf):
                used.add(inf["file"]); done = True; print("ok", k, flush=True); break
    if not done:
        missing.append(k)
    json.dump(F.IMG, open(F.JS, "w"), ensure_ascii=False, indent=1, sort_keys=True)
json.dump(missing, open(os.path.join(F.ROOT, "tools", "img_missing.json"), "w"))
print("faltan", len(missing), flush=True)
