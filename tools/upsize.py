"""Vuelve a descargar a 960 px las imágenes indicadas (misma fuente que _meta.json)."""
import json, os, sys, io, time
args = sys.argv[1:]; sys.argv = [sys.argv[0], "imgdl"]
sys.path.insert(0, os.path.dirname(__file__))
import fetch_html as F
from PIL import Image
M = "imgdl/_meta.json"; meta = json.load(open(M))
for k in args:
    v = meta[k]; fi = F.fileinfo(v["file"]); time.sleep(1)
    if not fi or not fi["orig"]: print("skip", k); continue
    print(k, "orig w", fi["w"], flush=True)
    if fi["w"] and fi["w"] <= 520: continue
    url = F.thumb(fi["orig"], 960) if (fi["w"] > 960 or v["file"].lower().endswith(".svg")) else fi["orig"]
    raw = F.get(url, binary=True)
    if not raw: print("fail", k); continue
    im = Image.open(io.BytesIO(raw)); im.load()
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA"); bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[-1]); im = bg
    im = im.convert("RGB")
    if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
    im.save(f"imgdl/{k}.jpg", "JPEG", quality=82, optimize=True, progressive=True)
    v["w"], v["h"] = im.width, im.height; json.dump(meta, open(M, "w"), ensure_ascii=False, indent=1)
    print("OK", k, im.width, flush=True); time.sleep(2)
