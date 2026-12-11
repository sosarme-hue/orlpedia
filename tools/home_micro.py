
WTYPE = {"Bacterias": "b", "Virus": "v", "Hongos": "f", "Parásitos": "p"}


def _tables():
    root = os.path.dirname(os.path.abspath(__file__))
    GEN, TEN, TES = {}, {}, {}
    for ln in open(os.path.join(root, "CATALOGO.txt"), encoding="utf-8"):
        c = ln.rstrip("\n").split("|")
        if len(c) > 9 and not ln.startswith("#"):
            GEN[c[7]] = c[8]
            TEN[f"{c[0]}/{c[3]}"] = c[6]
            TES[f"{c[0]}/{c[3]}"] = c[5]
    return GEN, TEN, TES


def _have(allsec):
    return {f'{s}/{it["slug"]}' for s, items in allsec.items() for it in items}


def worlds_block(l, allsec, base, es):
    """Cuatro puertas (propuesta de Alex): bacterias, virus, hongos y parásitos."""
    cards = ""
    for n, (grp, (k, sub)) in enumerate(l["worlds"].items()):
        items = [it for it in allsec.get("microorganismos", []) if it.get("grupo") == grp]
        name = grp if es else {"Bacterias": "Bacteria", "Virus": "Viruses", "Hongos": "Fungi", "Parásitos": "Parasites"}[grp]
        cards += (f'<a class="world" href="{base}microorganismos/#catalogo" data-w="{k}"><span class="wbadge">0{n + 1}</span>'
                  f'<span><b>{esc(name)}</b><small>{esc(sub)}</small><em>{len(items)} {"fichas" if es else "profiles"}</em></span></a>')
    return f'<div class="wrap"><div class="worlds" id="mundos">{cards}</div></div>'


def catalog_block(lang, g, allsec, base, ui):
    """Catálogo de microorganismos con buscador y filtros por tipo (propuesta de Alex)."""
    es = ui == "es"
    l = L[ui]
    GEN, TEN, TES = _tables()
    endesc = {}
    if not es:
        for it in g["load_section"]("en", "microorganisms"):
            endesc[it["num"]] = it.get("desc", "")
    items = []
    for it in allsec.get("microorganismos", []):
        grp = it.get("grupo", "")
        k = f"microorganismos/{it['slug']}"
        items.append({"t": it["title"] if es else TEN.get(k, it["title"]), "o": TEN.get(k, "") if es else it["title"],
                      "d": it["desc"] if es else endesc.get(it["num"], it["desc"]), "g": grp if es else GEN.get(grp, grp),
                      "f": WTYPE.get(grp, "b"), "u": f"{base}microorganismos/{it['slug']}/"})
    if not items:
        return ""
    names = {"b": "Bacterias", "v": "Virus", "f": "Hongos", "p": "Parásitos"} if es else {"b": "Bacteria", "v": "Viruses", "f": "Fungi", "p": "Parasites"}
    chips = f'<button type="button" class="chip on" data-f="*">{l["cat_all"]} <small>{len(items)}</small></button>' + "".join(
        f'<button type="button" class="chip" data-f="{k}">{v} <small>{sum(1 for x in items if x["f"] == k)}</small></button>' for k, v in names.items())
    cards = "".join(f'<a class="ccard" href="{x["u"]}" data-f="{x["f"]}" data-s="{esc(slugify(x["t"] + " " + x["o"] + " " + x["d"]))}"><span class="tag">{esc(x["g"])}</span><h3>{esc(x["t"])}</h3><p>{esc(x["d"])}</p></a>' for x in items)
    js = """<script>(function(){var box=document.getElementById('catalogo');if(!box)return;var q=box.querySelector('input'),cs=box.querySelectorAll('.chip'),cards=box.querySelectorAll('.ccard'),n=box.querySelector('.ccount'),more=box.querySelector('.cmore'),f='*',all=false;function norm(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-');}function go(){var t=norm(q.value).replace(/^-|-$/g,''),k=0,shown=0;cards.forEach(function(c){var ok=(f=='*'||c.dataset.f==f)&&(!t||c.dataset.s.indexOf(t)>-1);if(ok)k++;var vis=ok&&(all||t||f!='*'||k<=12);c.hidden=!vis;});n.textContent=k;if(more)more.hidden=all||t||f!='*'||k<=12;}cs.forEach(function(b){b.addEventListener('click',function(){cs.forEach(function(x){x.classList.remove('on');x.setAttribute('aria-pressed','false');});b.classList.add('on');b.setAttribute('aria-pressed','true');f=b.dataset.f;go();});});q.addEventListener('input',go);if(more)more.addEventListener('click',function(){all=true;go();});document.querySelectorAll('[data-w]').forEach(function(a){a.addEventListener('click',function(e){var b=box.querySelector('.chip[data-f="'+a.dataset.w+'"]');if(b){e.preventDefault();b.click();box.scrollIntoView({behavior:'smooth'});}});});var h=location.hash.match(/^#catalogo-([bvfp])$/);if(h){var b=box.querySelector('.chip[data-f="'+h[1]+'"]');if(b)b.click();}go();})();</script>"""
    return f"""<section class="section wrap" id="catalogo">
  <div class="shead"><div><span class="eyebrow">{l['worlds_e']}</span><h2>{l['cat_h']}</h2></div><a class="btn" href="{base}microorganismos/">{l['cat_btn']}</a></div>
  <p style="margin:-6px 0 14px;color:var(--mute);max-width:760px">{l['cat_p']}</p>
  <div class="csearch"><input type="search" placeholder="{l['cat_ph']}" aria-label="{l['cat_ph']}"><span><b class="ccount">{len(items)}</b> {"fichas" if es else "profiles"}</span></div>
  <div class="tlchips cchips">{chips}</div>
  <div class="cgrid">{cards}</div>
  <p style="text-align:center;margin:16px 0 0"><button type="button" class="btn cmore">{l['cat_more'].format(n=len(items))}</button></p>
</section>{js}"""


def clinical_block(l, allsec, base, es):
    """Del síntoma al agente: áreas clínicas con sus fichas (propuesta de Alex)."""
    GEN, TEN, TES = _tables()
    groups = []
    for it in allsec.get("enfermedades", []):
        if it.get("grupo") and it["grupo"] not in groups:
            groups.append(it["grupo"])
    cards = ""
    for n, grp in enumerate(groups):
        its = [it for it in allsec["enfermedades"] if it.get("grupo") == grp]
        d = CLIN_DESC.get(grp, ("", ""))[0 if es else 1]
        links = "".join(f'<li><a href="{base}enfermedades/{it["slug"]}/">{esc(it.get("short") or (it["title"] if es else TEN.get("enfermedades/" + it["slug"], it["title"])))}</a></li>' for it in its)
        cards += f'<div class="door clin"><span class="tag">{n + 1:02d}</span><h3>{esc(grp if es else GEN.get(grp, grp))}</h3><p style="color:var(--mute);margin:4px 0 8px">{esc(d)}</p><ul>{links}</ul></div>'
    return f"""<section class="section wrap" id="clinica">
  <div class="shead"><div><span class="eyebrow">{l['clin_e']}</span><h2>{l['clin_h']}</h2></div><p>{l['clin_p']}</p></div>
  <div class="doors clins">{cards}</div>
</section>"""


def _acc(rows, base, es, have, more, cls="box"):
    out = ""
    for a, b, c, d, u in rows:
        link = f' <a href="{base}{u}/">{more}</a>' if u in have else ""
        out += f'<details class="{cls}"><summary>{esc(a if es else b)}</summary><p>{esc(c if es else d)}{link}</p></details>'
    return out


def hubs_block(l, allsec, base, es):
    have = _have(allsec)
    return f"""<section class="featured" id="especiales"><div class="wrap section">
  <div class="shead"><div><span class="eyebrow">{l['hub_e']}</span><h2>{l['hub_h']}</h2></div><p>{l['hub_p']}</p></div>
  <div class="hub-grid">
    <article class="hub" id="covid"><h3 class="hub-title"><a href="{base}enfermedades/covid-19/">COVID-19</a></h3><p>{l['covid_sub']}</p>{_acc(COVID, base, es, have, l['hub_more'], "")}</article>
    <article class="hub" id="vih"><h3 class="hub-title"><a href="{base}enfermedades/infeccion-por-vih/">{l['hiv_t']}</a></h3><p>{l['hiv_sub']}</p>{_acc(HIV, base, es, have, l['hub_more'], "")}</article>
  </div>
</div></section>"""


def diag_block(l, allsec, base, es):
    have = _have(allsec)
    rows = DIAG
    half = (len(rows) + 1) // 2
    return f"""<section class="section diagnosis" id="diagnostico-integrado"><div class="wrap">
  <div class="shead"><div><span class="eyebrow">{l['diag_e']}</span><h2>{l['diag_h']}</h2></div><p>{l['diag_p']}</p></div>
  <div class="two"><div>{_acc(rows[:half], base, es, have, l['hub_more'])}</div><div>{_acc(rows[half:], base, es, have, l['hub_more'])}</div></div>
  <div class="ribbon">{l['diag_call']} <a href="{base}diagnostico/">{"Todas las pruebas →" if es else "All tests →"}</a></div>
</div></section>"""


def cards6(rows, base, es, have):
    return "".join(f'<a class="card" href="{base}{u}/"><span class="tag">{n + 1:02d}</span><h3>{esc(a if es else b)}</h3><p>{esc(c if es else d)}</p></a>' if u in have else
                   f'<div class="card"><span class="tag">{n + 1:02d}</span><h3>{esc(a if es else b)}</h3><p>{esc(c if es else d)}</p></div>' for n, (a, b, c, d, u) in enumerate(rows))


def drugs_block(allsec, base, es):
    GEN, TEN, TES = _tables()
    have = _have(allsec)
    rows = "".join(f'<tr><th scope="row">{esc(a if es else b)}</th><td>{esc(c if es else d)}</td><td>' + " · ".join(f'<a href="{base}{u}/">{esc(TES.get(u, u) if es else TEN.get(u, u))}</a>' for u in links if u in have) + "</td></tr>" for a, b, c, d, links in DRUG_ROWS)
    return f"""<section class="section wrap" id="familias-farmacos">
  <div class="shead"><div><span class="eyebrow">{"Medicamentos con contexto" if es else "Medicines in context"}</span><h2>{"Antimicrobianos: las familias principales" if es else "Antimicrobials: the main families"}</h2></div><a class="btn" href="{base}farmacos/">{"Todos los fármacos →" if es else "All medicines →"}</a></div>
  <div class="table-scroll"><table class="dtable"><thead><tr><th>{"Familia" if es else "Family"}</th><th>{"Ejemplos de principios activos" if es else "Examples of active ingredients"}</th><th>{"Fichas" if es else "Articles"}</th></tr></thead><tbody>{rows}</tbody></table></div>
  <p class="meta">{"Ejemplos orientativos, sin dosis ni pautas. La indicación y la seguridad se comprueban en la ficha técnica vigente (CIMA, EMA) y en la guía local. No tomes antibióticos sin indicación médica ni guardes restos para otra vez." if es else "Examples only, without doses or regimens. Indications and safety are checked in the current product information (EMA, MHRA) and local guidance. Do not take antibiotics without a prescription or keep leftovers for later."}</p>
</section>"""


def sources_block(l, base, fp):
    rows = "".join(f'<div class="source"><span>{esc(o)}</span><a href="{u}" rel="noopener" target="_blank">{esc(t)} ↗</a><time>{esc(y)}</time></div>' for o, y, t, u in l["src_list"])
    return f"""<section class="section wrap" id="fuentes-portada">
  <div class="shead"><div><span class="eyebrow">{l['src_e']}</span><h2>{l['src_h']}</h2></div><a class="btn" href="{base}{fp}/">{l['fuentes_btn']}</a></div>
  <p style="margin:-6px 0 12px;color:var(--mute);max-width:720px">{l['src_p']}</p>
  <div class="sources">{rows}</div>
  <p class="meta">{l['src_note2']}</p>
</section>"""


def home(lang, g, allsec, posts, data, mirror=False, en_posts=False):
    """Portada. Con mirror=True genera la portada inglesa con el contenido en español."""
    T, page, write, SECTIONS = g["T"], g["page"], g["write"], g["SECTIONS"]
    card_img, fdate = g["card_img"], g["fdate"]
    ui = "en" if mirror else lang
    es = ui == "es"
    l, t = L[ui], T[ui]
    W = dict(l.get("w", {}))
    if en_posts:
        W["in_es"] = ""
    lp = "en/" if ui == "en" else ""
    r = "./" if ui == "es" else "../"
    base = "../" if mirror else "./"
    secs, stx = SECTIONS[lang], SECTIONS[ui]
    n = lambda k: len(allsec.get(k, []))
    have = _have(allsec)
    qchips = "".join(f'<button type="button" class="qchip" data-q="{esc(q)}">{esc(q)}</button>' for q in l["qchips"])
    corecards = "".join(f'<a class="card big" href="{base}{s[0]}/">{card_img(s[4], r)}<span class="tag">{esc(st[1])}</span><h3>{esc(st[2])}</h3><p>{esc(st[3])}</p><span class="more">{n(s[0])} {W.get("fichas", "fichas")} →</span></a>' for s, st in zip(secs[:3], stx[:3]))
    doors = "".join(f'<div class="door"><span class="tag">{a}</span><h3><a href="{base}{u0}">{b}</a></h3><ul>' + "".join(f'<li><a href="{base}{u}">{nm}</a></li>' for u, nm in links) + "</ul></div>" for a, b, u0, links in l["doors"])
    feat = [(s, st) for s, st in zip(secs[3:], stx[3:]) if allsec.get(s[0])]
    featcards = "".join(f'<a class="card" href="{base}{s[0]}/">{card_img(s[4], r)}<span class="tag">{esc(st[1])}</span><h3>{esc(st[2])}</h3><p>{esc(st[3])}</p><span class="more">{n(s[0])} {W.get("art", "artículos")} →</span></a>' for s, st in feat[:6])
    tchips = "".join(f'<a class="tchip" href="{base}{s[0]}/">{esc(st[1])} <small>{n(s[0])}</small></a>' for s, st in feat[6:]) + "".join(f'<a class="tchip" href="{base}{u}/">{esc(nm)}</a>' for u, nm in W.get("chips", [("historia", "Historia"), ("glosario", "Glosario"), ("fuentes", "Fuentes")]))
    hl = data["HISTORIA"]
    pick = [hl[i][:3] for i in data.get("HISTORIA_PORTADA", []) if i < len(hl)]
    eras = "".join(f'<div class="era"><time>{esc(y)}</time><h3 style="color:#fff;margin:4px 0">{esc(h)}</h3><p>{re.sub("<[^>]+>", "", tx)[:150].rsplit(" ", 1)[0].rstrip(".,;:")}…</p></div>' for y, h, tx, *_ in pick)
    pcards = "".join(f'<a class="card post" href="{base}blog/{p["slug"]}/">{card_img(p.get("img"), r)}<span class="tag"><time datetime="{p["date"]}">{fdate(p["date"], ui)}</time>{W.get("in_es", "")}</span><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="more">{t["read"]}</span></a>' for p in posts[:3])
    reccards = "".join(f'<a class="card" href="{({"quiz/": "./quiz/", "preguntas-frecuentes/": "./faq/"}.get(u, base + u) if mirror else base + u)}"><span class="tag">{W.get("rec", "Recurso")}</span><h3>{h}</h3><p>{d}</p><span class="more">{W.get("open", "Abrir")} →</span></a>' for u, h, d in l["rec"])
    hp, fp = (L["es"]["hist"], L["es"]["fuentes"]) if mirror else (l["hist"], l["fuentes"])
    pb = "./" if mirror else base
    body = f"""<section class="wrap hero">
  <div>
    <span class="eyebrow">{l['eyebrow']}</span>
    <h1>{l['h1']}</h1>
    <p class="lead">{l['lead']}</p>
    <form class="search" role="search" onsubmit="return false"><input type="search" id="q" placeholder="{l['ph']}" aria-label="{l['btn']}" autocomplete="off"><button type="submit">{l['btn']}</button><div class="results" id="results" hidden></div></form>
    <p class="qchips"><span>{l['qtry']}</span>{qchips}</p>
    <p class="hnote">{l['note']}</p>
  </div>
  {mosaic(lang, g, allsec, r, lp, ui, base)}
</section>
{worlds_block(l, allsec, base, es)}

{catalog_block(lang, g, allsec, base, ui)}

<section class="section wrap" id="nucleo">
  <div class="shead"><div><span class="eyebrow">{l['core_e']}</span><h2>{l['core_h']}</h2></div><p>{l['core_p']}</p></div>
  <div class="grid feat">{corecards}</div>
</section>

{clinical_block(l, allsec, base, es)}

{hubs_block(l, allsec, base, es)}

{diag_block(l, allsec, base, es)}

<section class="section wrap" id="tratamiento">
  <div class="shead"><div><span class="eyebrow">{l['ther_e']}</span><h2>{l['ther_h']}</h2></div><p>{l['ther_p']}</p></div>
  <div class="grid">{cards6(THER, base, es, have)}</div>
</section>

{drugs_block(allsec, base, es)}

<section class="wrap section"><div class="split2">
  <div class="dark2"><h2>{l['res_h']}</h2><p>{l['res_p']}</p><a class="btn" href="{base}{l['res_link']}">{l['res_btn']}</a></div>
  <div class="fam"><span class="eyebrow">{l['fam_e']}</span><h2>{l['fam_h']}</h2><p>{l['fam_p']}</p><a class="btn primary" href="{base}{l['fam_link']}">{l['fam_btn']}</a></div>
</div></section>

<section class="section wrap" id="prevencion-portada">
  <div class="shead"><div><span class="eyebrow">{l['prev_e']}</span><h2>{l['prev_h']}</h2></div><p>{l['prev_p']}</p></div>
  <div class="grid">{cards6(PREV, base, es, have)}</div>
</section>

<section class="section wrap">
  <div class="shead"><div><span class="eyebrow">{l['doors_e']}</span><h2>{l['doors_h']}</h2></div></div>
  <div class="doors">{doors}</div>
</section>

<section class="section wrap" id="mapa">
  <div class="shead"><div><span class="eyebrow">{l['map_e']}</span><h2>{l['map_h']}</h2></div><a class="btn" href="{base}temas/">{W.get("all", "Todos los temas")} →</a></div>
  <div class="grid feat">{featcards}</div>
  <div class="tchips"><span>{W.get("more", "Más temas:")}</span>{tchips}</div>
</section>

<section class="darkband"><div class="wrap section">
  <div class="shead"><div><span class="eyebrow">{l['hist_e']}</span><h2 style="color:#fff">{l['hist_h']}</h2></div><a class="btn" href="{base}{hp}/">{l['hist_btn']}</a></div>
  <div class="eras">{eras}</div>
</div></section>

<section class="section wrap">
  <div class="shead"><div><span class="eyebrow">{l['blog_e']}</span><h2>{l['blog_h']}</h2></div><a class="btn" href="{base}blog/">{l['blog_btn']}</a></div>
  <div class="grid">{pcards}</div>
</section>

<section class="section wrap">
  <div class="shead"><div><span class="eyebrow">{l['rec_e']}</span><h2>{l['rec_h']}</h2></div></div>
  <div class="grid">{reccards}</div>
</section>

{sources_block(l, base, fp)}

<section class="wrap" style="margin-bottom:22px"><div class="door" style="background:var(--soft2);display:grid;grid-template-columns:auto 1fr auto;gap:22px;align-items:center" id="autor">
  <span class="sym" style="width:64px;height:64px;border:1.5px solid var(--accent2);border-radius:50%;display:grid;place-items:center;font:30px var(--serif);color:var(--accent2)">AR</span>
  <div><span class="tag">{l['who_t']}</span><h3 style="margin:6px 0">{l['who_h']}</h3><p style="margin:0;color:var(--mute)">{l['who_p']}</p></div>
  <a class="btn" href="{pb}{g['PROJECT'][ui][0][0]}/">{l['who_btn']}</a>
</div></section>
<section class="wrap"><div class="door" style="display:flex;justify-content:space-between;gap:20px;align-items:center;flex-wrap:wrap">
  <div><span class="tag">{l['ed_t']}</span><h3>{l['ed_h']}</h3><p style="margin:0;color:var(--mute)">{l['ed_p']}</p></div>
  <a class="btn primary" href="{pb}{g['PROJECT'][ui][1][0]}/">{l['ed_btn']}</a>
</div></section>"""
    if mirror:
        PAIR, avail_en = g["PAIR"], g["avail"]("en")

        def _map(m):
            es_path = m.group(1)
            en = PAIR.get(es_path)
            if en is None:
                parts = es_path.strip("/").split("/")
                if len(parts) == 2 and g.get("ES2EN"):
                    en = g["ES2EN"].get(es_path)
            if en and (en.split("/")[0] in avail_en or en == "topics/"):
                return f'href="./{en}"'
            return f'href="../{es_path}" hreflang="es"'
        body = re.sub(r'href="\.\./([a-z0-9][a-z0-9/-]*/)"', _map, body)
    title = l.get("title", "Microbiolopedia · Enciclopedia de microbiología humana y enfermedades infecciosas")
    write(lp, page(ui, lp, title, t["desc"], body, full_title=True, og_img="portada-fleming"))

