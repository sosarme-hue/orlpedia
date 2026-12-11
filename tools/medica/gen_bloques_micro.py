# Genera bloques.json para el instalador de Medicapedia (_microbiolopedia): recuadros «Hoy · Microbiolopedia» en enf/ y f/ (es, en, ca).
import runpy, json, sys, html, os
from collections import defaultdict
R = os.path.dirname(os.path.abspath(__file__)); U = os.path.join(R, "..", "..")
d = runpy.run_path(os.path.join(U, "src/enlaces.py")); CA = runpy.run_path(os.path.join(R, "ca_micro.py"))["CA"]
T = {}
for l in open(os.path.join(U, "CATALOGO.txt")):
    if l.startswith("#") or "|" not in l: continue
    p = [x.strip() for x in l.split("|")]
    T[p[0] + "/" + p[3]] = (p[5], p[6], CA.get(p[3], p[5]), p[1] + "/" + p[4])
C = "#1f5f6b"; C2 = "#132e38"
STY = ('<style>.mic{background:var(--papel);border:1px solid var(--linea);border-left:5px solid %s;border-radius:16px;padding:18px 22px;margin:26px 0;font-family:var(--ui)}'
 '.mic p.mic-ey{margin:0;font:700 .78rem var(--ui);letter-spacing:.08em;text-transform:uppercase;color:%s}'
 '.mic h2{text-transform:none;letter-spacing:normal;margin:4px 0 6px;font:700 1.3rem var(--disp);color:var(--tinta)}'
 '.mic p{margin:0 0 12px;color:var(--tenue);font-size:.98rem;line-height:1.55}'
 '.mic ul{margin:0 0 4px;padding-left:1.2em}.mic li{margin:4px 0}'
 '.mic-btn{display:inline-block;background:%s;color:#fff!important;padding:9px 16px;border-radius:999px;font:600 .95rem var(--ui);text-decoration:none!important;margin:0 6px 6px 0}'
 '.mic-btn:hover{background:%s}@media(prefers-color-scheme:dark){.mic p.mic-ey{color:#8fd0dc}}</style>') % (C, C, C, C2)
TX = {
 "es": dict(ey="Hoy · Microbiolopedia", enf_h="{t}: causas, diagnóstico y tratamiento hoy",
   enf_p="Síntomas, pruebas, tratamientos actuales y qué preguntar en la consulta, con fuentes y guías actualizadas, en Microbiolopedia, nuestra enciclopedia hermana de microbiología y enfermedades infecciosas.",
   btn="Ver la ficha en Microbiolopedia ↗", f_h="Este fármaco hoy frente a las infecciones",
   f_p="Cómo se usa hoy este medicamento frente a bacterias, virus, hongos y parásitos, en Microbiolopedia, nuestra enciclopedia hermana de microbiología y enfermedades infecciosas:"),
 "en": dict(ey="Today · Microbiolopedia", enf_h="{t}: causes, diagnosis and treatment today",
   enf_p="Symptoms, tests, current treatments and what to ask your doctor, with up-to-date sources and guidelines, in Microbiolopedia, our sister encyclopedia of microbiology and infectious diseases.",
   btn="Read it on Microbiolopedia ↗", f_h="This medicine against infections today",
   f_p="How this medicine is used today against bacteria, viruses, fungi and parasites, in Microbiolopedia, our sister encyclopedia of microbiology and infectious diseases:"),
 "ca": dict(ey="Avui · Microbiolopedia", enf_h="{t}: causes, diagnòstic i tractament avui",
   enf_p="Símptomes, proves, tractaments actuals i què preguntar a la consulta, amb fonts i guies actualitzades, a Microbiolopedia, la nostra enciclopèdia germana de microbiologia i malalties infeccioses (en castellà).",
   btn="Veure la fitxa a Microbiolopedia (en castellà) ↗", f_h="Aquest fàrmac avui contra les infeccions",
   f_p="Com s'utilitza avui aquest medicament contra bacteris, virus, fongs i paràsits, a Microbiolopedia, la nostra enciclopèdia germana de microbiologia i malalties infeccioses (en castellà):"),
}
I = {"es": 0, "en": 1, "ca": 2}; PRE = {"es": "", "en": "en/", "ca": "ca/"}
e = html.escape
def url(k, lang): return f"https://microbiolopedia.com/en/{T[k][3]}/" if lang == "en" else f"https://microbiolopedia.com/{k}/"
enf_rev = defaultdict(list); f_rev = defaultdict(list)
for k, v in d["MEDICA"].items():
    for m in v: enf_rev[m].append(k)
for k, v in d["MEDICA_F"].items():
    for m in v: f_rev[m].append(k)
P = {}
for lang, x in TX.items():
    for m, ks in enf_rev.items():
        t = T[ks[0]][I[lang]]
        btns = "".join(f'<a class="mic-btn" href="{url(k, lang)}" target="_blank" rel="noopener">{e(x["btn"]) if len(ks)==1 else e(T[k][I[lang]]) + " ↗"}</a>' for k in ks)
        P[f"{PRE[lang]}enf/{m}.html"] = (f'<section class="mic" aria-label="Microbiolopedia">{STY}<p class="mic-ey">{e(x["ey"])}</p>'
            f'<h2>{e(x["enf_h"].format(t=t))}</h2><p>{e(x["enf_p"])}</p>{btns}</section>')
    for m, ks in f_rev.items():
        lis = "".join(f'<li><a href="{url(k, lang)}" target="_blank" rel="noopener">{e(T[k][I[lang]])}</a> ↗</li>' for k in ks)
        P[f"{PRE[lang]}f/{m}.html"] = (f'<section class="mic" aria-label="Microbiolopedia">{STY}<p class="mic-ey">{e(x["ey"])}</p>'
            f'<h2>{e(x["f_h"])}</h2><p>{e(x["f_p"])}</p><ul>{lis}</ul></section>')
json.dump({"paginas": P}, open(sys.argv[1], "w"), ensure_ascii=False)
print(len(P), "páginas;", len(enf_rev), "enf,", len(f_rev), "fármacos")
