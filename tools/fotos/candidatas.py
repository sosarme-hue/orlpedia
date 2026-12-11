"""Busca en Wikimedia Commons candidatas para cada clave de tools/fotos/consultas.txt
(clave|artículo de Wikipedia|consulta1;consulta2) y guarda tools/fotos/candidatas.json con metadatos y licencia."""
import json, os, re, sys, time, html, urllib.parse, urllib.request
D = os.path.dirname(os.path.abspath(__file__))
UA = "OralpediaImages/1.0 (https://oralpedia.org/; static encyclopedia)"
PAUSA = float(os.environ.get("PAUSA", "2"))
FREE = re.compile(r"^(public domain|pd|cc0|cc[- ]by(-sa)?( \d\.\d)?|cc by(-sa)? [\d.]+.*)", re.I)

def get(url):
    for i in range(15):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60)
            d = json.loads(r.read()); time.sleep(PAUSA); return d
        except urllib.error.HTTPError as e:
            ra = e.headers.get("retry-after") if e.headers else None
            time.sleep((int(ra) + 2) if ra and ra.isdigit() else 15) if e.code == 429 else time.sleep(3)
        except Exception:
            time.sleep(3)
    return {}

def strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()

def lead(wiki):
    if not wiki: return []
    out = []
    for lang in ("en", "es"):
        d = get(f"https://{lang}.wikipedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "titles": wiki, "prop": "pageimages", "piprop": "name", "format": "json", "redirects": 1}))
        for p in d.get("query", {}).get("pages", {}).values():
            if p.get("pageimage"): out.append(p["pageimage"].replace("_", " "))
        if out: break
    return out

def search(q, n=8):
    d = get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "list": "search", "srsearch": q + " filetype:bitmap", "srnamespace": 6, "srlimit": n, "format": "json"}))
    return [x["title"][5:] for x in d.get("query", {}).get("search", [])]

def info(files):
    out = {}
    for i in range(0, len(files), 50):
        chunk = files[i:i+50]
        d = get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "titles": "|".join("File:" + f for f in chunk), "prop": "imageinfo|categories", "cllimit": "max", "clshow": "!hidden",
            "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 1200, "format": "json", "redirects": 1}))
        q = d.get("query", {})
        back = {}
        for n in q.get("normalized", []) + q.get("redirects", []): back[n["to"]] = back.get(n["from"], n["from"])
        for p in q.get("pages", {}).values():
            r = rec(p)
            if not r: continue
            out[r["file"]] = r
            orig = back.get(p["title"])
            if orig: out[orig[5:]] = r
        print("info", i, flush=True)
    return out

def rec(p):
            ii = p.get("imageinfo")
            if not ii: return None
            ii = ii[0]; m = ii.get("extmetadata", {})
            lic = strip(m.get("LicenseShortName", {}).get("value", ""))
            ok = bool(FREE.match(lic)) and "nc" not in lic.lower() and "-nd" not in lic.lower() and ii.get("width", 0) >= 640 and ii.get("mime") in ("image/jpeg", "image/png", "image/tiff")
            rec = {"file": p["title"][5:], "ok": ok, "thumb": ii.get("thumburl") or ii["url"], "w": ii.get("thumbwidth") or ii.get("width"), "h": ii.get("thumbheight") or ii.get("height"),
                   "W": ii.get("width"), "mime": ii.get("mime"), "artist": strip(m.get("Artist", {}).get("value", ""))[:200], "license": lic,
                   "license_url": strip(m.get("LicenseUrl", {}).get("value", "")), "page": ii.get("descriptionurl"),
                   "desc": strip(m.get("ImageDescription", {}).get("value", ""))[:300], "cats": [c["title"][9:] for c in p.get("categories", [])][:8]}
            return rec

if __name__ == "__main__":
    CJ = os.path.join(D, "candidatas.json"); IJ = os.path.join(D, "info.json")
    res = json.load(open(CJ)) if os.path.exists(CJ) else {}
    inf = json.load(open(IJ)) if os.path.exists(IJ) else {}
    lines = [l.rstrip("\n").split("|") for l in open(os.path.join(D, sys.argv[1] if len(sys.argv) > 1 else "consultas.txt")) if l.strip()]
    # 1) imágenes principales de los artículos de Wikipedia (en), por lotes de 50
    wikis = sorted({w for _, w, _ in lines if w})
    leadmap = {}
    for i in range(0, len(wikis), 50):
        d = get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "titles": "|".join(wikis[i:i+50]), "prop": "pageimages", "piprop": "name", "format": "json", "redirects": 1}))
        q = d.get("query", {}); back = {}
        for n in q.get("normalized", []) + q.get("redirects", []): back[n["to"]] = back.get(n["from"], n["from"])
        for p in q.get("pages", {}).values():
            if p.get("pageimage"):
                leadmap[back.get(p["title"], p["title"])] = p["pageimage"].replace("_", " ")
                leadmap[p["title"]] = p["pageimage"].replace("_", " ")
    print("leads", len(leadmap), flush=True)
    # 2) búsquedas (generator=search devuelve ya la licencia)
    for n, (k, wiki, qs) in enumerate(lines):
        if k in res and len(sys.argv) <= 1: continue
        fs = [leadmap[wiki]] if wiki in leadmap else []
        for q in qs.split(";")[:int(os.environ.get("NQ", "9"))]:
            d = get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "generator": "search", "gsrsearch": q + " filetype:bitmap", "gsrnamespace": 6, "gsrlimit": 8,
                "prop": "imageinfo|categories", "cllimit": "max", "clshow": "!hidden", "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 1200, "format": "json"}))
            pages = sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
            for p in pages:
                r = rec(p)
                if r:
                    inf[r["file"]] = r
                    if r["file"] not in fs: fs.append(r["file"])
        res[k] = {"files": fs}
        print(n, k, len(fs), flush=True)
        if n % 10 == 0:
            json.dump(inf, open(IJ, "w"), ensure_ascii=False, indent=0); json.dump(res, open(CJ, "w"), ensure_ascii=False, indent=0)
    miss = sorted({f for v in res.values() for f in v["files"] if f not in inf})
    inf.update(info(miss))
    json.dump(inf, open(IJ, "w"), ensure_ascii=False, indent=0)
    json.dump(res, open(CJ, "w"), ensure_ascii=False, indent=0)
    print("hecho", len(res), len(inf))
