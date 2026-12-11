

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


def _organ(it):
    s = it["slug"]
    if s in SLUG_ORGAN:
        return SLUG_ORGAN[s]
    return GROUP_ORGAN.get(it.get("grupo", ""), "x")


def organs_block(l, allsec, base, es):
    """Explora por órganos (propuesta de Alex): cada órgano abre el catálogo filtrado."""
    have = _have(allsec)
    items = allsec.get("enfermedades", [])
    cards = ""
    for n, (k, nes, nen, ses, sen, anat) in enumerate(ORGANS):
        cnt = sum(1 for it in items if _organ(it) == k or (k == "c" and _organ(it) == "f" and it.get("grupo") == "Colon, recto y ano"))
        cnt = sum(1 for it in items if _organ(it) == k)
        anat_l = f'<a class="olink" href="{base}{anat}/">{"Anatomía y función" if es else "Anatomy and function"} →</a>' if anat in have else ""
        cards += (f'<div class="world organ"><button type="button" class="obtn" data-o="{k}"><span class="wbadge">{n + 1:02d}</span>'
                  f'<span><b>{esc(nes if es else nen)}</b><small>{esc(ses if es else sen)}</small><em>{cnt} {"fichas" if es else "articles"}</em></span></button>{anat_l}</div>')
    return f"""<section class="section wrap" id="organos" style="padding-bottom:8px">
  <div class="shead"><div><span class="eyebrow">{l['org_e']}</span><h2>{l['org_h']}</h2></div><p>{l['org_p']}</p></div>
  <div class="worlds organs">{cards}</div>
</section>"""


def catalog_block(lang, g, allsec, base, ui):
    """Catálogo de enfermedades con buscador y filtros por órgano (propuesta de Alex)."""
    es = ui == "es"
    l = L[ui]
    GEN, TEN, TES = _tables()
    endesc = {}
    if not es:
        for it in g["load_section"]("en", "conditions"):
            endesc[it["num"]] = it.get("desc", "")
    items = []
    for it in allsec.get("enfermedades", []):
        grp = it.get("grupo", "")
        k = f"enfermedades/{it['slug']}"
        o = _organ(it)
        fl = o + (" o" if it["slug"] in SLUG_CANCER and o != "o" else "")
        items.append({"t": it["title"] if es else TEN.get(k, it["title"]), "o": TEN.get(k, "") if es else it["title"],
                      "d": it["desc"] if es else endesc.get(it["num"], it["desc"]), "g": grp if es else GEN.get(grp, grp),
                      "f": fl, "u": f"{base}enfermedades/{it['slug']}/"})
    if not items:
        return ""
    names = [(k, a if es else b) for k, a, b, *_ in ORGANS[:7]] + [(k, a if es else b) for k, a, b in ORG_FILTER_EXTRA] + [("x", ORGANS[7][1] if es else ORGANS[7][2])]
    chips = f'<button type="button" class="chip on" data-f="*">{l["cat_all"]} <small>{len(items)}</small></button>' + "".join(
        f'<button type="button" class="chip" data-f="{k}">{esc(v)} <small>{sum(1 for x in items if k in x["f"].split())}</small></button>' for k, v in names)
    cards = "".join(f'<a class="ccard" href="{x["u"]}" data-f="{x["f"]}" data-s="{esc(slugify(x["t"] + " " + x["o"] + " " + x["d"]))}"><span class="tag">{esc(x["g"])}</span><h3>{esc(x["t"])}</h3><p>{esc(x["d"])}</p></a>' for x in items)
    js = """<script>(function(){var box=document.getElementById('catalogo');if(!box)return;var q=box.querySelector('input'),cs=box.querySelectorAll('.chip'),cards=box.querySelectorAll('.ccard'),n=box.querySelector('.ccount'),more=box.querySelector('.cmore'),f='*',all=false;
function norm(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-');}
function run(){var v=norm(q.value||''),c=0,shown=0;cards.forEach(function(el){var ok=(f==='*'||(' '+el.getAttribute('data-f')+' ').indexOf(' '+f+' ')>-1)&&(!v||el.getAttribute('data-s').indexOf(v)>-1);if(ok){c++;}var vis=ok&&(all||v||f!=='*'||c<=12);el.hidden=!vis;});n.textContent=c;more.hidden=(all||v||f!=='*'||c<=12);}
q.addEventListener('input',run);cs.forEach(function(b){b.addEventListener('click',function(){f=b.getAttribute('data-f');cs.forEach(function(x){x.classList.toggle('on',x===b);});run();});});
more.addEventListener('click',function(){all=true;run();});
document.querySelectorAll('.obtn').forEach(function(b){b.addEventListener('click',function(){var o=b.getAttribute('data-o');cs.forEach(function(x){if(x.getAttribute('data-f')===o){x.click();}});box.scrollIntoView({behavior:'smooth'});});});
run();})();</script>"""
    return f"""<section class="section wrap" id="catalogo">
  <div class="shead"><div><span class="eyebrow">{l['cat_e']}</span><h2>{l['cat_h']}</h2></div><a class="btn" href="{base}enfermedades/">{l['cat_btn']}</a></div>
  <p style="margin:-6px 0 14px;color:var(--mute);max-width:760px">{l['cat_p']}</p>
  <div class="csearch"><input type="search" placeholder="{l['cat_ph']}" aria-label="{l['cat_ph']}"><span><b class="ccount">{len(items)}</b> {"fichas" if es else "articles"}</span></div>
  <div class="tlchips cchips">{chips}</div>
  <div class="cgrid">{cards}</div>
  <p style="text-align:center;margin:16px 0 0"><button type="button" class="btn cmore">{l['cat_more'].format(n=len(items))}</button></p>
</section>{js}"""


def _acc(rows, base, es, have, more, cls="box"):
    out = ""
    for a, b, c, d, u in rows:
        link = f' <a href="{base}{u}/">{more}</a>' if u in have else ""
        out += f'<details class="{cls}"><summary>{esc(a if es else b)}</summary><p>{esc(c if es else d)}{link}</p></details>'
    return out


def symptoms_block(l, allsec, base, es):
    GEN, TEN, TES = _tables()
    have = _have(allsec)
    cards = ""
    for n, (a, b, c, d, links) in enumerate(SYMPTOMS):
        lis = "".join(f'<li><a href="{base}{u}/">{esc(TES.get(u, u) if es else TEN.get(u, u))}</a></li>' for u in links if u in have)
        cards += f'<div class="door clin"><span class="tag">{n + 1:02d}</span><h3>{esc(a if es else b)}</h3><p style="color:var(--mute);margin:4px 0 8px">{esc(c if es else d)}</p><ul>{lis}</ul></div>'
    return f"""<section class="section wrap" id="sintomas-portada">
  <div class="shead"><div><span class="eyebrow">{l['sym_e']}</span><h2>{l['sym_h']}</h2></div><p>{l['sym_p']}</p></div>
  <div class="doors clins">{cards}</div>
  <div class="fam" style="margin-top:18px"><span class="eyebrow">{l['fam_e']}</span><h3 style="margin:4px 0 6px">{l['fam_h']}</h3><p style="margin:0 0 12px">{l['fam_p']}</p><a class="btn primary" href="{base}{l['fam_link']}">{l['fam_btn']}</a></div>
</section>"""


def hubs_block(l, allsec, base, es):
    have = _have(allsec)
    arts = ""
    for k, tes, ten, ses, sen, main, rows in HUBS:
        h = f'<a href="{base}{main}/">{esc(tes if es else ten)}</a>' if main in have else esc(tes if es else ten)
        arts += f'<article class="hub" id="{k}"><h3 class="hub-title">{h}</h3><p>{esc(ses if es else sen)}</p>{_acc(rows, base, es, have, l["hub_more"], "")}</article>'
    return f"""<section class="featured" id="destacados"><div class="wrap section">
  <div class="shead"><div><span class="eyebrow">{l['hub_e']}</span><h2>{l['hub_h']}</h2></div><p>{l['hub_p']}</p></div>
  <div class="hub-grid hub4">{arts}</div>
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


def sources_block(l, base, fp):
    rows = "".join(f'<div class="source"><span>{esc(o)}</span><p style="margin:0">' + (f'<a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)} ↗</a>' if u else f'<b>{esc(t)}</b>') + f'<br><small style="color:var(--mute)">{esc(j)}</small></p><time>{esc(y)}</time></div>' for o, y, t, j, u, r in l["src_list"])
    return f"""<section class="section wrap" id="fuentes-portada">
  <div class="shead"><div><span class="eyebrow">{l['src_e']}</span><h2>{l['src_h']}</h2></div><a class="btn" href="{base}{fp}/">{l['fuentes_btn']}</a></div>
  <p style="margin:-6px 0 12px;color:var(--mute);max-width:720px">{l['src_p']}</p>
  <div class="sources">{rows}</div>
  <p class="meta">{l['src_note2']}</p>
</section>"""


def home(lang, g, allsec, posts, data, mirror=False, en_posts=False):
    """Portada (propuesta de Alex). Con mirror=True genera la portada inglesa a partir de las fichas españolas."""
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
    sidx = {s[0]: i for i, s in enumerate(secs)}
    core = [k for k in ("guias-de-actuacion", "tratamientos", "farmacos", "valores-normales", "novedades", "diagnostico") if allsec.get(k)]
    corecards = "".join(f'<a class="card" href="{base}{secs[sidx[k]][0]}/">{card_img(secs[sidx[k]][4], r)}<span class="tag">{esc(stx[sidx[k]][1])}</span><h3>{esc(stx[sidx[k]][2])}</h3><p>{esc(stx[sidx[k]][3])}</p><span class="more">{n(k)} {W.get("art", "fichas")} →</span></a>' for k in core)
    hl = data["HISTORIA"]
    pick = [hl[i][:3] for i in data.get("HISTORIA_PORTADA", []) if i < len(hl)]
    eras = "".join(f'<div class="era"><time>{esc(y)}</time><h3 style="margin:4px 0">{esc(h)}</h3><p>{re.sub("<[^>]+>", "", tx)[:150].rsplit(" ", 1)[0].rstrip(".,;:")}…</p></div>' for y, h, tx, *_ in pick)
    pcards = "".join(f'<a class="card post" href="{base}blog/{p["slug"]}/">{card_img(p.get("img"), r)}<span class="tag"><time datetime="{p["date"]}">{fdate(p["date"], ui)}</time>{W.get("in_es", "")}</span><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="more">{t["read"]}</span></a>' for p in posts[:3])
    faq = "".join(f'<details class="box"><summary>{esc(a if es else b)}</summary><p>{esc(c if es else d)}' + (f' <a href="{base}{u}/">{l["hub_more"]}</a>' if (u in have or u == "quiz") else "") + "</p></details>" for a, b, c, d, u in FAQ_HOME)
    hp, fp = (L["es"]["hist"], L["es"]["fuentes"]) if mirror else (l["hist"], l["fuentes"])
    pb = "./" if mirror else base
    net = "".join(f'<a class="tchip" href="{u}" rel="noopener">{esc(nm)} ↗</a>' for nm, u in g["NETWORK"])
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
{organs_block(l, allsec, base, es)}
{catalog_block(lang, g, allsec, base, ui)}
{symptoms_block(l, allsec, base, es)}
{hubs_block(l, allsec, base, es)}
{diag_block(l, allsec, base, es)}

<section class="section wrap" id="practica">
  <div class="shead"><div><span class="eyebrow">{l['core_e']}</span><h2>{l['core_h']}</h2></div><p>{l['core_p']}</p></div>
  <div class="grid">{corecards}</div>
</section>

<section class="section wrap" id="contexto">
  <div class="shead"><div><span class="eyebrow">{l['ctx_e']}</span><h2>{l['ctx_h']}</h2></div><p>{l['ctx_p']}</p></div>
  <div class="grid">{cards6(NUTRI, base, es, have)}</div>
  <div class="grid" style="margin-top:14px">{cards6(CONTEXTS, base, es, have)}</div>
</section>

<section class="history"><div class="wrap section">
  <div class="shead"><div><span class="eyebrow">{l['hist_e']}</span><h2>{l['hist_h']}</h2></div><a class="btn" href="{base}{hp}/">{l['hist_btn']}</a></div>
  <div class="eras">{eras}</div>
</div></section>

<section class="section wrap">
  <div class="shead"><div><span class="eyebrow">{l['blog_e']}</span><h2>{l['blog_h']}</h2></div><a class="btn" href="{base}blog/">{l['blog_btn']}</a></div>
  <div class="grid">{pcards}</div>
</section>

<section class="section wrap" id="dudas">
  <div class="shead"><div><span class="eyebrow">{l['faq_e']}</span><h2>{l['faq_h']}</h2></div><a class="btn" href="{base}preguntas-frecuentes/">{l['faq_btn']}</a></div>
  <div class="two"><div>{faq}</div></div>
</section>

{sources_block(l, base, fp)}

<section class="wrap" style="margin-bottom:22px"><div class="door" style="background:var(--soft2);display:grid;grid-template-columns:auto 1fr auto;gap:22px;align-items:center" id="autor">
  <span class="sym" style="width:64px;height:64px;border:1.5px solid var(--accent2);border-radius:50%;display:grid;place-items:center;font:30px var(--serif);color:var(--accent2)">AR</span>
  <div><span class="tag">{l['who_t']}</span><h3 style="margin:6px 0">{l['who_h']}</h3><p style="margin:0;color:var(--mute)">{l['who_p']}</p></div>
  <a class="btn" href="{pb}{g['PROJECT'][ui][0][0]}/">{l['who_btn']}</a>
</div></section>
<section class="wrap"><div class="door" style="display:flex;justify-content:space-between;gap:20px;align-items:center;flex-wrap:wrap">
  <div><span class="tag">{l['ed_t']}</span><h3>{l['ed_h']}</h3><p style="margin:0;color:var(--mute)">{l['ed_p']}</p><p class="tchips" style="margin:12px 0 0"><span>{l['net_h']}:</span>{net}</p></div>
  <a class="btn primary" href="{pb}{g['PROJECT'][ui][1][0]}/">{l['ed_btn']}</a>
</div></section>"""
    if mirror:
        PAIR, avail_en = g["PAIR"], g["avail"]("en")

        def _map(m):
            es_path = m.group(1)
            en = PAIR.get(es_path)
            if en and (en.split("/")[0] in avail_en or en == "topics/"):
                return f'href="./{en}"'
            return f'href="../{es_path}" hreflang="es"'
        body = re.sub(r'href="\.\./([a-z0-9][a-z0-9/-]*/)"', _map, body)
    write(lp, page(ui, lp, l["title"], t["desc"], body, full_title=True, og_img="portada"))
