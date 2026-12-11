# Genera bloques.json para el instalador de Medicapedia (_uronephropedia): recuadros «Hoy · Uronephropedia» en enf/ y f/ (es, en, ca).
import runpy, json, sys, html, os
from collections import defaultdict
R = os.path.dirname(os.path.abspath(__file__)); U = os.path.join(R, "..", "..")
d = runpy.run_path(os.path.join(U, "src/enlaces.py")); CA = runpy.run_path(os.path.join(R, "ca.py"))["CA"]
T = {}
for l in open(os.path.join(U, "CATALOGO.txt")):
    if l.startswith("#") or "|" not in l: continue
    p = [x.strip() for x in l.split("|")]
    T[p[0] + "/" + p[3]] = (p[5], p[6], CA.get(p[3], p[5]), p[1] + "/" + p[4])
C = "#7a2f3b"; C2 = "#a8701c"
STY = ('<style>.uro{background:var(--papel);border:1px solid var(--linea);border-left:5px solid %s;border-radius:16px;padding:18px 22px;margin:26px 0;font-family:var(--ui)}'
 '.uro p.uro-ey{margin:0;font:700 .78rem var(--ui);letter-spacing:.08em;text-transform:uppercase;color:%s}'
 '.uro h2{text-transform:none;letter-spacing:normal;margin:4px 0 6px;font:700 1.3rem var(--disp);color:var(--tinta)}'
 '.uro p{margin:0 0 12px;color:var(--tenue);font-size:.98rem;line-height:1.55}'
 '.uro ul{margin:0 0 4px;padding-left:1.2em}.uro li{margin:4px 0}'
 '.uro-btn{display:inline-block;background:%s;color:#fff!important;padding:9px 16px;border-radius:999px;font:600 .95rem var(--ui);text-decoration:none!important;margin:0 6px 6px 0}'
 '.uro-btn:hover{background:%s}@media(prefers-color-scheme:dark){.uro p.uro-ey{color:#e7a3ad}}</style>') % (C, C, C, C2)
TX = {
 "es": dict(ey="Hoy · Uronephropedia", enf_h="{t}: diagnóstico y tratamiento hoy",
   enf_p="Síntomas, pruebas, tratamientos actuales y qué preguntar en la consulta, con fuentes y guías actualizadas, en Uronephropedia, nuestra enciclopedia hermana de urología y nefrología.",
   btn="Ver la ficha en Uronephropedia ↗", f_h="Este fármaco hoy en urología y nefrología",
   f_p="Cómo se usa hoy este medicamento en las enfermedades del riñón y de las vías urinarias, en Uronephropedia, nuestra enciclopedia hermana de urología y nefrología:"),
 "en": dict(ey="Today · Uronephropedia", enf_h="{t}: diagnosis and treatment today",
   enf_p="Symptoms, tests, current treatments and what to ask your doctor, with up-to-date sources and guidelines, in Uronephropedia, our sister encyclopedia of urology and nephrology.",
   btn="Read it on Uronephropedia ↗", f_h="This medicine in urology and nephrology today",
   f_p="How this medicine is used today for diseases of the kidneys and urinary tract, in Uronephropedia, our sister encyclopedia of urology and nephrology:"),
 "ca": dict(ey="Avui · Uronephropedia", enf_h="{t}: diagnòstic i tractament avui",
   enf_p="Símptomes, proves, tractaments actuals i què preguntar a la consulta, amb fonts i guies actualitzades, a Uronephropedia, la nostra enciclopèdia germana d'urologia i nefrologia (en castellà).",
   btn="Veure la fitxa a Uronephropedia (en castellà) ↗", f_h="Aquest fàrmac avui en urologia i nefrologia",
   f_p="Com s'utilitza avui aquest medicament en les malalties del ronyó i de les vies urinàries, a Uronephropedia, la nostra enciclopèdia germana d'urologia i nefrologia (en castellà):"),
}
I = {"es": 0, "en": 1, "ca": 2}; PRE = {"es": "", "en": "en/", "ca": "ca/"}
e = html.escape
def url(k, lang): return f"https://uronephropedia.com/en/{T[k][3]}/" if lang == "en" else f"https://uronephropedia.com/{k}/"
enf_rev = defaultdict(list); f_rev = defaultdict(list)
for k, v in d["MEDICA"].items():
    for m in v: enf_rev[m].append(k)
for k, v in d["MEDICA_F"].items():
    for m in v: f_rev[m].append(k)
P = {}
for lang, x in TX.items():
    for m, ks in enf_rev.items():
        t = T[ks[0]][I[lang]]
        btns = "".join(f'<a class="uro-btn" href="{url(k, lang)}" target="_blank" rel="noopener">{e(x["btn"]) if len(ks)==1 else e(T[k][I[lang]]) + " ↗"}</a>' for k in ks)
        P[f"{PRE[lang]}enf/{m}.html"] = (f'<section class="uro" aria-label="Uronephropedia">{STY}<p class="uro-ey">{e(x["ey"])}</p>'
            f'<h2>{e(x["enf_h"].format(t=t))}</h2><p>{e(x["enf_p"])}</p>{btns}</section>')
    for m, ks in f_rev.items():
        lis = "".join(f'<li><a href="{url(k, lang)}" target="_blank" rel="noopener">{e(T[k][I[lang]])}</a> ↗</li>' for k in ks)
        P[f"{PRE[lang]}f/{m}.html"] = (f'<section class="uro" aria-label="Uronephropedia">{STY}<p class="uro-ey">{e(x["ey"])}</p>'
            f'<h2>{e(x["f_h"])}</h2><p>{e(x["f_p"])}</p><ul>{lis}</ul></section>')
json.dump({"paginas": P}, open(sys.argv[1], "w"), ensure_ascii=False)
print(len(P), "páginas;", len(enf_rev), "enf,", len(f_rev), "fármacos")
