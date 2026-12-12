# Genera bloques.json para el instalador de Medicapedia (_orlpedia): recuadro «Hoy · Orlpedia» en enf/ (es, en, ca).
import runpy, json, sys, html, os
from collections import defaultdict
R = os.path.dirname(os.path.abspath(__file__)); U = os.path.join(R, "..", "..")
d = runpy.run_path(os.path.join(U, "src/enlaces.py"))
T = {}
for l in open(os.path.join(U, "CATALOGO.txt"), encoding="utf-8"):
    if l.startswith("#") or "|" not in l: continue
    p = [x.strip() for x in l.split("|")]
    T[p[0] + "/" + p[3]] = (p[5], p[6], p[5], p[1] + "/" + p[4])
C = "#226a77"; C2 = "#173e46"
STY = ('<style>.orl{background:var(--papel);border:1px solid var(--linea);border-left:5px solid %s;border-radius:16px;padding:18px 22px;margin:26px 0;font-family:var(--ui)}'
 '.orl p.orl-ey{margin:0;font:700 .78rem var(--ui);letter-spacing:.08em;text-transform:uppercase;color:%s}'
 '.orl h2{text-transform:none;letter-spacing:normal;margin:4px 0 6px;font:700 1.3rem var(--disp);color:var(--tinta)}'
 '.orl p{margin:0 0 12px;color:var(--tenue);font-size:.98rem;line-height:1.55}'
 '.orl-btn{display:inline-block;background:%s;color:#fff!important;padding:9px 16px;border-radius:999px;font:600 .95rem var(--ui);text-decoration:none!important;margin:0 6px 6px 0}'
 '.orl-btn:hover{background:%s}@media(prefers-color-scheme:dark){.orl p.orl-ey{color:#8fd0da}}</style>') % (C, C, C, C2)
TX = {
 "es": dict(ey="Hoy · Orlpedia", h="{t}: diagnóstico y tratamiento hoy",
   p="Síntomas, pruebas, tratamientos actuales y qué preguntar en la consulta, con fuentes y guías actualizadas, en Orlpedia, nuestra enciclopedia hermana de otorrinolaringología.",
   btn="Ver la ficha en Orlpedia ↗"),
 "en": dict(ey="Today · Orlpedia", h="{t}: diagnosis and treatment today",
   p="Symptoms, tests, current treatments and what to ask your doctor, with up-to-date sources and guidelines, in Orlpedia, our sister encyclopedia of ear, nose and throat medicine.",
   btn="Read it on Orlpedia ↗"),
 "ca": dict(ey="Avui · Orlpedia", h="{t}: diagnòstic i tractament avui",
   p="Símptomes, proves, tractaments actuals i què preguntar a la consulta, amb fonts i guies actualitzades, a Orlpedia, la nostra enciclopèdia germana d'otorinolaringologia (en castellà).",
   btn="Veure la fitxa a Orlpedia (en castellà) ↗"),
}
I = {"es": 0, "en": 1, "ca": 2}; PRE = {"es": "", "en": "en/", "ca": "ca/"}
e = html.escape
def url(k, lang): return f"https://orlpedia.com/en/{T[k][3]}/" if lang == "en" else f"https://orlpedia.com/{k}/"
rev = defaultdict(list)
for k, v in d["MEDICA"].items():
    for m in v: rev[m].append(k)
P = {}
for lang, x in TX.items():
    for m, ks in rev.items():
        t = T[ks[0]][I[lang]] if len(ks) == 1 else (d["MEDICA_EN"][m] if lang == "en" else d["MEDICA_T"][m])
        btns = "".join(f'<a class="orl-btn" href="{url(k, lang)}" target="_blank" rel="noopener">{e(x["btn"]) if len(ks)==1 else e(T[k][I[lang]]) + " ↗"}</a>' for k in ks)
        P[f"{PRE[lang]}enf/{m}.html"] = (f'<section class="orl" aria-label="Orlpedia">{STY}<p class="orl-ey">{e(x["ey"])}</p>'
            f'<h2>{e(x["h"].format(t=t))}</h2><p>{e(x["p"])}</p>{btns}</section>')
json.dump({"paginas": P}, open(sys.argv[1], "w"), ensure_ascii=False)
print(len(P), "páginas;", len(rev), "enf")
