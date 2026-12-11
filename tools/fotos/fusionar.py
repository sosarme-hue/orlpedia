"""Genera src/imagenes.json, tools/remoto.json y _img/lista.json a partir de picks.tsv (Commons) y unsplash.tsv."""
import json, os, re
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(D))
inf = json.load(open(f"{D}/info.json"))
keys = {l.split("|")[9].strip() for l in open(f"{R}/CATALOGO.txt") if not l.startswith("#") and l.count("|") >= 9}
IMG, rem = {}, {}
def clean(a):
    a = re.sub(r"\s+", " ", a or "").strip()
    a = re.sub(r"^(Own work,?\s*)", "", a, flags=re.I)
    a = re.sub(r"^No machine-readable author provided\.\s*(.+?)(~commonswiki)? assumed \(based on copyright claims\)\.?", r"\1", a)
    a = re.sub(r"(Unknown author)+", "Autor desconocido", a).replace("Unknown photographer", "Autor desconocido")
    if a == "Unknown": a = "Autor desconocido"
    a = re.sub(r"\s*Author info - Reusing images.*", "", a)
    a = re.sub(r"\s*This image was made by.*", "", a)
    a = re.sub(r"\s*Diese Datei aus meinem Archiv.*", "", a)
    a = re.sub(r"\s*uploaded by .*", "", a)
    if len(a) > 110: a = a[:107].rsplit(" ", 1)[0] + "…"
    return a or "Wikimedia Commons"
for l in open(f"{D}/picks.tsv"):
    if "\t" not in l or l.startswith("#"): continue
    k, f = l.rstrip("\n").split("\t")[:2]
    assert k in keys, k
    r = inf[f]; assert r["ok"], f
    u = r["thumb"].split("?")[0].replace("https://thumb.wikimedia.org/", "https://upload.wikimedia.org/")
    assert u.startswith("https://upload.wikimedia.org/"), u
    w, h = r["w"], r["h"]
    if w > 1200: h = round(h * 1200 / w); w = 1200
    rem[k] = u
    art = clean(r["artist"])
    if art == "Wikimedia Commons" and "Wellcome" in f: art = "Wellcome Collection"
    IMG[k] = {"file": r["file"], "artist": art, "license": r["license"], "license_url": r["license_url"],
              "page": r["page"], "desc": r["desc"][:200], "via": "oral", "w": w, "h": h, "remoto": True}
for l in open(f"{D}/unsplash.tsv"):
    if l.startswith("#") or "\t" not in l: continue
    k, pid, photo, art, slug, desc = l.rstrip("\n").split("\t")
    assert k in keys and k not in IMG, k
    rem[k] = f"https://images.unsplash.com/{photo}?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&w=1200&q=80"
    IMG[k] = {"file": pid, "artist": art, "license": "Licencia Unsplash", "license_url": "https://unsplash.com/license",
              "page": f"https://unsplash.com/photos/{slug}", "desc": desc, "via": "unsplash", "source": "Unsplash", "remoto": True}
assert len(set(rem.values())) == len(rem), "URL repetida"
json.dump(IMG, open(f"{R}/src/imagenes.json", "w"), ensure_ascii=False, indent=1, sort_keys=True)
json.dump(rem, open(f"{R}/tools/remoto.json", "w"), indent=0, sort_keys=True)
json.dump(rem, open(f"{R}/_img/lista.json", "w"), indent=0, sort_keys=True)
print("commons", sum(1 for v in IMG.values() if v["via"] == "oral"), "unsplash", sum(1 for v in IMG.values() if v["via"] == "unsplash"), "sin", len(keys - set(IMG)))
