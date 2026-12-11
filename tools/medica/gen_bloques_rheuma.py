# Genera bloques.json para el instalador de Medicapedia (_rheumatopedia): recuadros «Hoy · Rheumatopedia» en enf/ y f/ (es, en, ca).
import runpy, json, sys, html, os, glob, re
from collections import defaultdict
R = os.path.dirname(os.path.abspath(__file__)); U = os.path.join(R, "..", "..")
d = runpy.run_path(os.path.join(U, "src/enlaces.py")); CA = runpy.run_path(os.path.join(R, "ca_rheuma.py"))["CA"]
SEC = {"enfermedades": "conditions", "farmacos": "medicines", "tratamientos": "treatments"}
def ficha(lang, sec, pat):
    f = glob.glob(os.path.join(U, "src", lang, sec, pat))[0]
    return os.path.basename(f)[:2], os.path.basename(f)[3:-3], re.search(r"^title: (.*)$", open(f, encoding="utf-8").read(), re.M).group(1).strip()
T = {}
for k in set(d["MEDICA"]) | set(d["MEDICA_F"]):
    s, sl = k.split("/"); n, _, tes = ficha("es", s, f"*-{sl}.md"); _, slen, ten = ficha("en", SEC[s], f"{n}-*.md")
    T[k] = (tes, ten, CA[sl], f"{SEC[s]}/{slen}")
C = "#17665f"; C2 = "#164b48"
STY = ('<style>.reu{background:var(--papel);border:1px solid var(--linea);border-left:5px solid %s;border-radius:16px;padding:18px 22px;margin:26px 0;font-family:var(--ui)}'
 '.reu p.reu-ey{margin:0;font:700 .78rem var(--ui);letter-spacing:.08em;text-transform:uppercase;color:%s}'
 '.reu h2{text-transform:none;letter-spacing:normal;margin:4px 0 6px;font:700 1.3rem var(--disp);color:var(--tinta)}'
 '.reu p{margin:0 0 12px;color:var(--tenue);font-size:.98rem;line-height:1.55}'
 '.reu ul{margin:0 0 4px;padding-left:1.2em}.reu li{margin:4px 0}'
 '.reu-btn{display:inline-block;background:%s;color:#fff!important;padding:9px 16px;border-radius:999px;font:600 .95rem var(--ui);text-decoration:none!important;margin:0 6px 6px 0}'
 '.reu-btn:hover{background:%s}@media(prefers-color-scheme:dark){.reu p.reu-ey{color:#7fd0bf}}</style>') % (C, C, C, C2)
TX = {
 "es": dict(ey="Hoy · Rheumatopedia", enf_h="{t}: diagnóstico y tratamiento hoy",
   enf_p="Síntomas, pruebas, tratamientos actuales y qué preguntar en la consulta, con fuentes y guías de las sociedades de reumatología, en Rheumatopedia, nuestra enciclopedia hermana de reumatología.",
   btn="Ver la ficha en Rheumatopedia ↗", f_h="Estos fármacos hoy en reumatología",
   f_p="Cómo se usan hoy estos medicamentos en las enfermedades reumáticas, en Rheumatopedia, nuestra enciclopedia hermana de reumatología:"),
 "en": dict(ey="Today · Rheumatopedia", enf_h="{t}: diagnosis and treatment today",
   enf_p="Symptoms, tests, current treatments and what to ask your doctor, with sources and rheumatology society guidelines, in Rheumatopedia, our sister encyclopedia of rheumatology.",
   btn="Read it on Rheumatopedia ↗", f_h="These medicines in rheumatology today",
   f_p="How these medicines are used today in rheumatic diseases, in Rheumatopedia, our sister encyclopedia of rheumatology:"),
 "ca": dict(ey="Avui · Rheumatopedia", enf_h="{t}: diagnòstic i tractament avui",
   enf_p="Símptomes, proves, tractaments actuals i què preguntar a la consulta, amb fonts i guies de les societats de reumatologia, a Rheumatopedia, la nostra enciclopèdia germana de reumatologia (en castellà).",
   btn="Veure la fitxa a Rheumatopedia (en castellà) ↗", f_h="Aquests fàrmacs avui en reumatologia",
   f_p="Com s'utilitzen avui aquests medicaments en les malalties reumàtiques, a Rheumatopedia, la nostra enciclopèdia germana de reumatologia (en castellà):"),
}
I = {"es": 0, "en": 1, "ca": 2}; PRE = {"es": "", "en": "en/", "ca": "ca/"}
e = html.escape
def url(k, lang): return f"https://rheumatopedia.com/en/{T[k][3]}/" if lang == "en" else f"https://rheumatopedia.com/{k}/"
enf_rev = defaultdict(list); f_rev = defaultdict(list)
for k, v in d["MEDICA"].items():
    for m in v: enf_rev[m].append(k)
for k, v in d["MEDICA_F"].items():
    for m in v: f_rev[m].append(k)
P = {}
for lang, x in TX.items():
    for m, ks in enf_rev.items():
        t = T[ks[0]][I[lang]] if len(ks) == 1 else d["MEDICA_EN" if lang == "en" else "MEDICA_T"].get(m, d["MEDICA_T"][m])
        if lang == "ca" and len(ks) > 1: t = None
        h = x["enf_h"].format(t=t) if t else x["ey"]
        btns = "".join(f'<a class="reu-btn" href="{url(k, lang)}" target="_blank" rel="noopener">{e(x["btn"]) if len(ks)==1 else e(T[k][I[lang]]) + " ↗"}</a>' for k in ks)
        P[f"{PRE[lang]}enf/{m}.html"] = (f'<section class="reu" aria-label="Rheumatopedia">{STY}<p class="reu-ey">{e(x["ey"])}</p>'
            f'<h2>{e(h)}</h2><p>{e(x["enf_p"])}</p>{btns}</section>')
    for m, ks in f_rev.items():
        lis = "".join(f'<li><a href="{url(k, lang)}" target="_blank" rel="noopener">{e(T[k][I[lang]])}</a> ↗</li>' for k in ks)
        P[f"{PRE[lang]}f/{m}.html"] = (f'<section class="reu" aria-label="Rheumatopedia">{STY}<p class="reu-ey">{e(x["ey"])}</p>'
            f'<h2>{e(x["f_h"])}</h2><p>{e(x["f_p"])}</p><ul>{lis}</ul></section>')
json.dump({"paginas": P}, open(sys.argv[1], "w"), ensure_ascii=False)
print(len(P), "páginas;", len(enf_rev), "enf,", len(f_rev), "fármacos")
