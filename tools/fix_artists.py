"""Rehace el campo artist de las imágenes con autor mal leído (plantillas Creator de Commons)."""
import json, re, sys, os, time, html
sys.argv = [sys.argv[0], "imgdl"]
sys.path.insert(0, os.path.dirname(__file__))
import fetch_html as F
M = "imgdl/_meta.json"; meta = json.load(open(M))
for k, v in meta.items():
    a = v.get("artist", "")
    lu = v.get("license_url", "")
    if lu.startswith("//"): v["license_url"] = "https:" + lu
    if "mw-parser" in a or "{" in a:
        s = F.get(v["page"])
        name = ""
        if s:
            m = re.search(r'id="creator"[^>]*>(.*?)</', s, re.S) or re.search(r'class="[^"]*\bcreator\b[^"]*"[^>]*>.*?<bdi>(.*?)</bdi>', s, re.S)
            if m: name = F.tx(m.group(1))
            if not name:
                m = re.search(r'id="fileinfotpl_aut"[^>]*>.*?</td>\s*<td[^>]*>(.*?)</td>', s, re.S)
                if m:
                    t = F.tx(m.group(1)); name = re.split(r"\s(?:\(\d|Description|Date of birth|\d{3,4}\s?[–-])", t)[0]
        v["artist"] = (name or "Autor desconocido")[:80]
        print(k, "->", v["artist"]); time.sleep(2)
json.dump(meta, open(M, "w"), ensure_ascii=False, indent=1)
