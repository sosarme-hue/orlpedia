#!/usr/bin/env python3
"""Comprueba fichas de Orlpedia. Uso: python3 tools/check.py [archivos.md ...]  (sin argumentos: todas)."""
import os, re, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = {}
SEC_EN = {}
for line in open(os.path.join(ROOT, "CATALOGO.txt"), encoding="utf-8"):
    if line.startswith("#") or "|" not in line:
        continue
    p = line.rstrip("\n").split("|")
    ses, sen, n, sles, slen = p[:5]
    CAT[(ses, str(int(n)).zfill(2))] = dict(ses=ses, sen=sen, n=n, sles=sles, slen=slen, title=p[5], grupo_es=p[7], grupo_en=p[8], img=p[9])
    SEC_EN[sen] = ses
VALID = {f"{c['ses']}/{c['sles']}" for c in CAT.values()}
SECS = {c["ses"] for c in CAT.values()}
EXTRA = {"glosario", "quiz", "fuentes", "blog", "temas"}
NEEDS_RES = {"oido-nariz-y-garganta", "audiologia", "sintomas", "enfermedades", "urgencias", "novedades"}


def check(fp):
    errs, warn = [], []
    rel = os.path.relpath(fp, os.path.join(ROOT, "src"))
    parts = rel.split(os.sep)
    if len(parts) != 3:
        return [f"ruta inesperada {rel}"], [], 0
    lang, sec, fn = parts
    ses = sec if lang == "es" else SEC_EN.get(sec)
    if not ses:
        return [f"sección desconocida {sec}"], [], 0
    m = re.match(r"(\d+)-(.+)\.md$", fn)
    if not m:
        return [f"nombre de archivo inválido {fn}"], [], 0
    n, slug = m.groups()
    c = CAT.get((ses, str(int(n)).zfill(2)))
    if not c:
        return [f"nº {n} no está en el catálogo de {ses}"], [], 0
    exp = c["sles"] if lang == "es" else c["slen"]
    if slug != exp:
        errs.append(f"slug {slug} != catálogo {exp}")
    other = os.path.join(ROOT, "src", "en" if lang == "es" else "es", c["sen"] if lang == "es" else c["ses"], f"{n}-{c['slen'] if lang == 'es' else c['sles']}.md")
    if not os.path.exists(other):
        warn.append("falta la pareja " + os.path.relpath(other, ROOT))
    raw = open(fp, encoding="utf-8").read()
    if not raw.startswith("---\n"):
        errs.append("la cabecera no empieza por ---")
        return errs, warn, 0
    try:
        head, body = raw[4:].split("\n---", 1)
    except ValueError:
        errs.append("cabecera sin cierre ---")
        return errs, warn, 0
    meta = {}
    for line in head.splitlines():
        if not line.strip():
            errs.append("línea en blanco en la cabecera")
            continue
        if ":" not in line:
            errs.append(f"línea de cabecera sin «:» -> {line[:60]}")
            continue
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()
    for k in ("title", "desc", "img"):
        if not meta.get(k):
            errs.append(f"falta {k}")
    if meta.get("img") and meta["img"] != c["img"]:
        warn.append(f"img {meta['img']} != catálogo {c['img']}")
    g = c["grupo_es"] if lang == "es" else c["grupo_en"]
    if ses != "personajes" and meta.get("grupo") != g:
        warn.append(f"grupo «{meta.get('grupo')}» != catálogo «{g}»")
    if ses == "personajes":
        for k in ("vida", "pais", "campo", "aporte"):
            if not meta.get(k):
                errs.append(f"falta {k}")
    elif ses not in ("personajes", "historia") and meta.get("health") != "si":
        errs.append("falta health: si")
    for r in [x.strip() for x in meta.get("rel", "").split(",") if x.strip()]:
        if r not in VALID:
            errs.append(f"rel inválido {r}")
    for href in re.findall(r"\]\((\.\.[^)\s]*)\)", body):
        h = href.split("#")[0]
        mm = re.fullmatch(r"\.\./\.\./([a-z0-9-]+)/(?:([a-z0-9-]+)/)?", h)
        if mm:
            a, b = mm.groups()
            if b:
                ok = f"{a}/{b}" in VALID
            else:
                ok = a in SECS or a in EXTRA
        else:
            mm = re.fullmatch(r"\.\./([a-z0-9-]+)/", h)
            ok = bool(mm) and f"{ses}/{mm.group(1)}" in VALID
        if not ok:
            errs.append(f"enlace roto {href}")
    if re.search(r"medicapedia|microbiolopedia|farmacos\.ai", body, re.I):
        warn.append("no pongas enlaces a Medicapedia/Farmacos.ai en el cuerpo")
    src_h = "## Fuentes" if lang == "es" else "## Sources"
    hs = re.findall(r"^## .+$", body, re.M)
    if not hs or hs[-1].strip() != src_h:
        errs.append(f"la última sección no es «{src_h}»")
    if ses in NEEDS_RES:
        res = "**En resumen**" if lang == "es" else "**In brief**"
        if res not in body.split("\n## ", 1)[0]:
            errs.append(f"falta el recuadro {res} antes del primer ##")
    # Criterio editorial: fuentes vigentes y pertinentes (sin exigir años concretos); solo se avisa si no hay ninguna.
    fu = body.rsplit(src_h, 1)[-1] if src_h in body else ""
    nsrc = len(re.findall(r"^\s*(?:\d+\.|[-*])\s+\S", fu, re.M))
    if nsrc == 0:
        warn.append(f"no hay ninguna fuente en {src_h}")
    # Revisión clínica independiente (opcional): si consta, que esté completa y con fecha AAAA-MM-DD
    rk = ("revisor", "especialidad", "revision") if lang == "es" else ("reviewer", "specialty", "reviewed")
    if any(meta.get(k) for k in rk):
        for k in rk:
            if not meta.get(k):
                warn.append(f"revisión clínica incompleta: falta {k}")
        if meta.get(rk[2]) and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", meta[rk[2]]):
            errs.append(f"{rk[2]} debe tener el formato AAAA-MM-DD")
    for k in ("updated", "actualizado"):
        if meta.get(k) and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", meta[k]):
            errs.append(f"{k} debe tener el formato AAAA-MM-DD")
    words = len(re.findall(r"\w+", body))
    nlinks = len(re.findall(r"\]\(\.\.", body))
    if nlinks < 6:
        warn.append(f"solo {nlinks} enlaces internos")
    return errs, warn, words


def main():
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, "src", "*", "*", "[0-9]*-*.md")))
    files = [f for f in files if "/blog/" not in f]
    bad = 0
    for fp in files:
        fp = os.path.abspath(fp)
        e, w, n = check(fp)
        tag = "ERROR" if e else ("aviso" if w else "ok")
        print(f"{tag:5} {n:5d} palabras  {os.path.relpath(fp, ROOT)}")
        for x in e:
            print("      ✗", x)
        for x in w:
            print("      ·", x)
        bad += bool(e)
    print(f"\n{len(files)} archivos, {bad} con errores")


if __name__ == "__main__":
    main()
