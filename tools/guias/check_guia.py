"""Comprueba una guía reescrita: frontmatter, esquemas, longitud y enlaces internos."""
import os, re, sys
ROOT = "/home/user/work/gastro"
slugs = set()
for sec in os.listdir(os.path.join(ROOT, "src", "es")):
    d = os.path.join(ROOT, "src", "es", sec)
    if os.path.isdir(d):
        for f in os.listdir(d):
            if f.endswith(".md"):
                slugs.add(sec + "/" + re.sub(r"^\d+-", "", f[:-3]))
                slugs.add(sec)
ok = True
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if not s.startswith("---"):
        print(p, "ERROR: falta frontmatter"); ok = False; continue
    head, body = s[3:].split("\n---", 1)
    for k in ("title", "desc", "img", "img_alt", "img_pie", "health", "grupo", "rel"):
        if not re.search(rf"^{k}:", head, re.M):
            print(p, "ERROR: falta", k); ok = False
    blocks = re.findall(r"^:::(esquema|escalones)[ \t]+.*?\n.*?^:::[ \t]*$", body, re.M | re.S)
    opens = len(re.findall(r"^:::(esquema|escalones)", body, re.M)); closes = len(re.findall(r"^:::[ \t]*$", body, re.M))
    if opens != closes or opens != len(blocks):
        print(p, f"ERROR: bloques ::: mal cerrados ({opens} abiertos, {closes} cerrados)"); ok = False
    if len(blocks) < 3:
        print(p, "ERROR: menos de 3 esquemas"); ok = False
    words = len(re.sub(r"[#*|:>\-=!?]", " ", body).split())
    if words < 3000:
        print(p, f"AVISO: solo {words} palabras")
    for l in re.findall(r"\]\((\.\./[^)]+)\)", body):
        t = re.sub(r"^(\.\./)+", "", l).split("#")[0].strip("/")
        if not l.startswith("../../") and "/" not in t:
            t = "guias-de-actuacion/" + t
        if t and t not in slugs:
            print(p, "ERROR: enlace interno inexistente", l); ok = False
    for h in ("En resumen", "In short"):
        pass
    print(p, f"{words} palabras, {len(blocks)} esquemas")
print("OK" if ok else "HAY ERRORES")
