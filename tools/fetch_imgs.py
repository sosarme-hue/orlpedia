"""Descarga y verifica imágenes de Commons para cada clave de imglist.py/override.json.
Solo acepta licencias libres (PD, CC0, CC BY, CC BY-SA). Escribe assets/img/<clave>.jpg y src/imagenes.json.
Uso: python3 tools/fetch_imgs.py [clave ...]   (sin claves: todas las que faltan)"""
import json, os, re, sys, time, io, html, urllib.parse, urllib.request
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "PediatripediaImages/1.0 (https://pediatripedia.com/; static encyclopedia)"
IMGDIR = os.path.join(ROOT, "assets", "img")
JS = os.path.join(ROOT, "src", "imagenes.json")
sys.path.insert(0, os.path.join(ROOT, "tools"))
from imglist import IMGS
OV = json.load(open(os.path.join(ROOT, "tools", "override.json")))
IMG = json.load(open(JS))
LOG = os.path.join(ROOT, "tools", "fetch_log.txt")


def get(url, raw=False, tries=5):
    i = 0; n429 = 0
    while i < tries:
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60)
            d = r.read()
            time.sleep(1.5)
            return d if raw else json.loads(d)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                n429 += 1
                if n429 > 120: return None
                time.sleep(60); continue
            if e.code == 404:
                return None
            i += 1; time.sleep(3)
        except Exception:
            i += 1; time.sleep(3)
    return None


def strip(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


FREE = re.compile(r"^(public domain|pd|cc0|cc[- ]by(-sa)?( \d\.\d)?|cc by(-sa)? [\d.]+.*)", re.I)


def info(fname):
    t = "File:" + fname.replace("File:", "")
    q = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "titles": t, "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata",
        "iiurlwidth": 1280, "format": "json", "redirects": 1})
    d = get(q)
    if not d:
        return None
    for p in d.get("query", {}).get("pages", {}).values():
        ii = p.get("imageinfo")
        if not ii:
            return None
        ii = ii[0]
        m = ii.get("extmetadata", {})
        lic = strip(m.get("LicenseShortName", {}).get("value", ""))
        if not FREE.match(lic) or "nc" in lic.lower() or "nd" in lic.lower().split("-"):
            return {"bad": lic}
        if ii.get("mime") not in ("image/jpeg", "image/png", "image/tiff"):
            if ii.get("mime") != "image/svg+xml":
                return {"bad": ii.get("mime")}
        if ii.get("width", 0) < 800:
            return {"bad": "small"}
        return {"file": p["title"][5:], "thumb": ii.get("thumburl") or ii["url"],
                "artist": strip(m.get("Artist", {}).get("value", ""))[:200] or "Wikimedia Commons",
                "license": lic, "license_url": strip(m.get("LicenseUrl", {}).get("value", "")),
                "page": ii.get("descriptionurl"), "desc": strip(m.get("ImageDescription", {}).get("value", ""))[:200]}
    return None


def lead(wiki):
    for lang in ("en", "es"):
        q = f"https://{lang}.wikipedia.org/w/api.php?" + urllib.parse.urlencode({
            "action": "query", "titles": wiki, "prop": "pageimages", "piprop": "name", "format": "json", "redirects": 1})
        d = get(q)
        if d:
            for p in d.get("query", {}).get("pages", {}).values():
                if p.get("pageimage"):
                    return p["pageimage"]
    return None


def search(q):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "list": "search", "srsearch": q + " filetype:bitmap", "srnamespace": 6, "srlimit": 6, "format": "json"})
    d = get(u)
    return [x["title"][5:] for x in (d or {}).get("query", {}).get("search", [])]


def save(key, inf):
    b = get(inf["thumb"].split("?")[0].replace("thumb.wikimedia.org", "upload.wikimedia.org"), raw=True)
    if not b:
        return False
    im = Image.open(io.BytesIO(b))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA"); bg = Image.new("RGB", im.size, (255, 255, 255)); bg.paste(im, mask=im.split()[-1]); im = bg
    im = im.convert("RGB")
    if im.width > 1200:
        im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
    im.save(os.path.join(IMGDIR, key + ".jpg"), quality=84, optimize=True, progressive=True)
    IMG[key] = {"file": inf["file"], "artist": inf["artist"], "license": inf["license"], "license_url": inf["license_url"],
                "page": inf["page"], "desc": inf["desc"], "via": inf.get("via", "list"), "w": im.width, "h": im.height}
    return True


def do(key):
    wiki, q = IMGS.get(key, ("", key))
    cands = [(f, "list") for f in OV.get(key, [])]
    tried = set()
    def attempt(f, via):
        if not f or f in tried:
            return False
        tried.add(f)
        inf = info(f)
        if inf and "file" in inf:
            inf["via"] = via
            return save(key, inf)
        return False
    for f, via in cands:
        if attempt(f, via):
            return "list"
    if wiki and attempt(lead(wiki), "lead"):
        return "lead"
    if q:
        for f in search(q):
            if attempt(f, "search"):
                return "search"
    return None


if __name__ == "__main__":
    keys = sys.argv[1:] or [k for k in IMGS if not os.path.exists(os.path.join(IMGDIR, k + ".jpg"))]
    log = open(LOG, "a")
    for i, k in enumerate(keys):
        r = do(k)
        log.write(f"{k}\t{r}\n"); log.flush()
        print(i, k, r, flush=True)
        if i % 10 == 0:
            json.dump(IMG, open(JS, "w"), ensure_ascii=False, indent=1, sort_keys=True)
    json.dump(IMG, open(JS, "w"), ensure_ascii=False, indent=1, sort_keys=True)
