#!/usr/bin/env python3
"""Genera CATALOGO.txt de Orlpedia. Formato: secES|secEN|nº|slugES|slugEN|TítuloES|TitleEN|grupoES|grupoEN|img"""
import os, re, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def slug(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("'", "").replace("’", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


S = []
exec(open(os.path.join(ROOT, "tools", "catalogo_orl_datos.py"), encoding="utf-8").read())

rows = []
for se, sn, grupos in S:
    n = 0
    for ges, gen, items in grupos:
        for tes, ten in items:
            n += 1
            s_es = slug(re.sub(r"\s*\((?!\d).*?\)", "", tes)) or slug(tes)
            s_en = slug(re.sub(r"\s*\((?!\d).*?\)", "", ten)) or slug(ten)
            rows.append((se, sn, f"{n:02d}", s_es, s_en, tes, ten, ges, gen, f"{se[:6]}-{s_es}"[:34]))
out = ["# sección ES | sección EN | nº | slug ES | slug EN | Título ES | Title EN | grupo ES | grupo EN | img"]
cur = None
for r in rows:
    if r[0] != cur:
        cur = r[0]; out.append(f"## {r[0].upper()} ({r[0]} / {r[1]})")
    out.append("|".join(r))
open(os.path.join(ROOT, "CATALOGO.txt"), "w").write("\n".join(out) + "\n")
from collections import Counter
print(Counter(r[0] for r in rows), len(rows))
print("dup", [k for k, v in Counter((r[0], r[3]) for r in rows).items() if v > 1], [k for k, v in Counter((r[1], r[4]) for r in rows).items() if v > 1])
