"""Orlpedia · páginas especiales: portada, páginas del proyecto, buscador, blog y 404."""
import html, json, os, re, unicodedata

esc = html.escape
ROOT = os.path.dirname(os.path.abspath(__file__))


def slugify(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def catalogo():
    """Filas de CATALOGO.txt: sección ES | sección EN | nº | slug ES | slug EN | título ES | título EN | grupo ES | grupo EN | img."""
    rows = []
    for line in open(os.path.join(ROOT, "CATALOGO.txt"), encoding="utf-8"):
        if "|" in line and not line.startswith("#"):
            rows.append(line.rstrip("\n").split("|"))
    return rows


def build(lang, g, allsec, search):
    for slug, _ in g["PROJECT"][lang]:
        if os.path.exists(os.path.join(g["pages_dir"](lang), slug + ".md")):
            g["simple_page"](lang, slug, search)
    blog(lang, g, search)
    es_ = lang == "es"
    sp = "buscar/index.html" if es_ else "en/search/index.html"
    body = ('<header class="phead wrap"><span class="eyebrow">' + ("Buscador" if es_ else "Search") + '</span><h1>' + ("Buscar en Orlpedia" if es_ else "Search Orlpedia") + '</h1>'
            '<p class="lead">' + ("Escribe un síntoma, una enfermedad, una prueba, un tratamiento o una sigla (VPPB, OMA, HINTS, CPAP…). Busca en títulos, apartados y texto de todas las fichas, y tolera faltas de ortografía." if es_ else "Type a symptom, a condition, a test, a treatment or an abbreviation (BPPV, AOM, HINTS, CPAP…). It searches titles, headings and text of every article and tolerates typos.") + '</p></header>'
            '<section class="wrap section srch-page"><div id="srch-page"><noscript>' + ("El buscador necesita JavaScript." if es_ else "The search needs JavaScript.") + '</noscript></div></section>')
    g["write"](sp, g["page"](lang, sp, "Buscar" if es_ else "Search", "Buscador de Orlpedia" if es_ else "Search Orlpedia", body, alt=("en/search/index.html" if es_ else "buscar/index.html")))
    home(lang, g, allsec)
    if lang == "es":
        out = ('<header class="phead wrap"><span class="eyebrow">404</span><h1>Página no encontrada</h1>'
               '<p class="lead">La dirección no existe o ha cambiado. Puedes volver a la portada o buscar en todos los temas.</p>'
               '<p><a class="btn primary" href="/">Volver a la portada</a></p></header>')
        h = g["page"]("es", "404.html", "Página no encontrada", "La página que buscas no existe.", out)
        h = h.replace('href="./', 'href="/').replace('src="./', 'src="/')
        g["write"]("404.html", h)


# ---------- Portada (sobre el diseño de Alex: /home/user/ref/orl-home.html, con el esquema del oído y las tres láminas) ----------
# Áreas de la portada: (id, letra, color) y los grupos del catálogo que muestran como tarjetas («sección|grupo ES»)
AREAS = {
    "oido": ["enfermedades|Oído externo y medio", "enfermedades|Audición y acúfenos", "enfermedades|Equilibrio y otoneurología",
             "enfermedades|Oído en la infancia, nervio facial y tumores", "sintomas|Oído y equilibrio"],
    "nariz": ["enfermedades|Rinitis y obstrucción nasal", "enfermedades|Senos paranasales", "enfermedades|Olfato, sangrado y traumatismos",
              "enfermedades|Rinología avanzada y base del cráneo", "sintomas|Nariz"],
    "garganta": ["enfermedades|Faringe, amígdalas y boca", "enfermedades|Laringe y voz", "enfermedades|Deglución y vía aérea", "sintomas|Garganta, voz y cuello"],
    "transversal": ["enfermedades|Cabeza y cuello", "enfermedades|ORL infantil", "enfermedades|Sueño y respiración", "audiologia|Voz, habla y logopedia"],
    "audiologia": ["audiologia|Audición y rehabilitación auditiva"],
}
# Descripción y, si hace falta, título propio de cada tarjeta: «sección|grupo» -> (desc ES, desc EN[, título ES, título EN])
GROUP_DESC = {
    "enfermedades|Oído externo y medio": ("Infecciones, ventilación del oído medio, tímpano y huesecillos.", "Infection, middle-ear ventilation, the eardrum and the ossicles."),
    "enfermedades|Audición y acúfenos": ("Pérdida auditiva de cualquier origen, ruido, ototoxicidad y acúfenos.", "Hearing loss of any cause, noise, ototoxicity and tinnitus."),
    "enfermedades|Equilibrio y otoneurología": ("Vértigo y mareo: del oído interno al cerebro, en coordinación con neurología.", "Vertigo and dizziness: from the inner ear to the brain, in coordination with neurology."),
    "enfermedades|Oído en la infancia, nervio facial y tumores": ("Sordera congénita, malformaciones, parálisis facial y tumores del hueso temporal.", "Congenital deafness, malformations, facial palsy and temporal bone tumours."),
    "sintomas|Oído y equilibrio": ("Qué puede significar cada síntoma, sus signos de alarma y quién debe valorarlo.", "What each symptom may mean, its warning signs and who should assess it.",
                                   "Síntomas del oído y del equilibrio", "Ear and balance symptoms"),
    "enfermedades|Rinitis y obstrucción nasal": ("Inflamación, alergia y estructuras que dificultan respirar por la nariz.", "Inflammation, allergy and structures that make nasal breathing hard."),
    "enfermedades|Senos paranasales": ("Rinosinusitis aguda y crónica, pólipos y complicaciones.", "Acute and chronic rhinosinusitis, polyps and complications."),
    "enfermedades|Olfato, sangrado y traumatismos": ("Pérdida y alteraciones del olfato, epistaxis, fracturas y cuerpos extraños.", "Loss and distortion of smell, nosebleeds, fractures and foreign bodies."),
    "enfermedades|Rinología avanzada y base del cráneo": ("Tumores nasosinusales, fístulas de líquido cefalorraquídeo y enfermedad sistémica.", "Sinonasal tumours, cerebrospinal fluid leaks and systemic disease."),
    "sintomas|Nariz": ("Nariz tapada, moqueo, sangrado, olfato y dolor facial: del síntoma al contexto.", "Blocked or runny nose, bleeding, smell and facial pain: from symptom to context.",
                       "Síntomas de la nariz", "Nose symptoms"),
    "enfermedades|Faringe, amígdalas y boca": ("Faringitis, amigdalitis, abscesos y otras alteraciones de la vía aerodigestiva superior.", "Pharyngitis, tonsillitis, abscesses and other upper aerodigestive tract disorders."),
    "enfermedades|Laringe y voz": ("Laringología, fonación y salud vocal: de la laringitis a las lesiones de las cuerdas vocales.", "Laryngology, phonation and vocal health: from laryngitis to vocal fold lesions."),
    "enfermedades|Deglución y vía aérea": ("Tragar con seguridad y respirar sin obstrucción: disfagia, estenosis y angioedema.", "Swallowing safely and breathing freely: dysphagia, stenosis and angioedema."),
    "sintomas|Garganta, voz y cuello": ("Dolor de garganta, ronquera, disfagia, bulto en el cuello, ronquido o estridor.", "Sore throat, hoarseness, dysphagia, a neck lump, snoring or stridor.",
                                        "Síntomas de garganta, voz y cuello", "Throat, voice and neck symptoms"),
    "enfermedades|Cabeza y cuello": ("Oncología, masas cervicales, glándulas salivales, tiroides y paratiroides.", "Oncology, neck masses, salivary glands, thyroid and parathyroid."),
    "enfermedades|ORL infantil": ("Vía aérea del niño, malformaciones congénitas y problemas propios de la infancia.", "The child's airway, congenital anomalies and problems specific to childhood."),
    "enfermedades|Sueño y respiración": ("Ronquido y apnea del sueño en adultos y niños, con valoración multidisciplinar.", "Snoring and sleep apnoea in adults and children, assessed by a multidisciplinary team."),
    "audiologia|Voz, habla y logopedia": ("Logopedia y rehabilitación de la voz, la deglución y el equilibrio, en coordinación con atención primaria.", "Speech and language therapy and rehabilitation of voice, swallowing and balance, coordinated with primary care.",
                                         "Rehabilitación y continuidad", "Rehabilitation and continuing care"),
    "audiologia|Audición y rehabilitación auditiva": ("Cribado, grados de pérdida, audífonos, implantes, acúfenos y accesibilidad.", "Screening, degrees of loss, hearing aids, implants, tinnitus and accessibility."),
}
SOURCES = [("AAO-HNS · Clinical Practice Guidelines", "Repositorio de guías de práctica clínica en ORL de la Academia Americana.", "ENT clinical practice guideline repository of the American Academy.", "https://www.entnet.org/quality-practice/quality-products/clinical-practice-guidelines/"),
           ("SEORL-CCC", "Sociedad Española de Otorrinolaringología y Cirugía de Cabeza y Cuello.", "Spanish Society of Otolaryngology and Head and Neck Surgery.", "https://seorl.net/"),
           ("NICE · NG98 Hearing loss in adults", "Evaluación y manejo de la pérdida auditiva en adultos.", "Assessment and management of hearing loss in adults.", "https://www.nice.org.uk/guidance/ng98"),
           ("EPOS 2020", "Documento europeo de posición sobre rinosinusitis y pólipos nasales.", "European position paper on rhinosinusitis and nasal polyps.", "https://doi.org/10.4193/Rhin20.600"),
           ("Bárány Society · ICVD", "Clasificación internacional de los trastornos vestibulares.", "International Classification of Vestibular Disorders.", "https://www.baranysociety.nl/"),
           ("OMS · World report on hearing (2021)", "Informe mundial sobre la audición de la Organización Mundial de la Salud.", "The World Health Organization's world report on hearing.", "https://www.who.int/publications/i/item/9789240020481")]
NET = [("Medpedia", "https://medpedia.net/"), ("Atención Primaria", "https://atencionprimaria.org/"), ("Cardiolopedia", "https://cardiolopedia.com/"), ("Dermatolopedia", "https://dermatolopedia.org/"), ("Enfermeria.si", "https://enfermeria.si/"),
       ("Epidemiopedia", "https://epidemiopedia.com/"), ("Farmacos.ai", "https://farmacos.ai/"), ("Gastroenteropedia", "https://gastroenteropedia.com/"), ("Geneticapedia", "https://geneticapedia.com/"), ("Gynecolopedia", "https://gynecolopedia.com/"),
       ("Hormonapedia", "https://hormonapedia.com/"), ("Medicapedia", "https://medicapedia.org/"), ("Microbiolopedia", "https://microbiolopedia.com/"), ("Neurolopedia", "https://neurolopedia.com/"), ("Oculopedia", "https://oculopedia.com/"),
       ("Oncolopedia", "https://oncolopedia.com/"), ("Oralpedia", "https://oralpedia.org/"), ("Pediatripedia", "https://pediatripedia.com/"), ("Psycholopedia", "https://psycholopedia.com/"), ("Pulmonopedia", "https://pulmonopedia.com/"),
       ("Rheumatopedia", "https://rheumatopedia.com/"), ("Uronephropedia", "https://uronephropedia.com/")]
PLATES = [("oido", "Anatomía del oído", "Anatomy of the ear", "Oído externo, medio e interno: del pabellón a la cóclea y los canales semicirculares.", "Outer, middle and inner ear: from the pinna to the cochlea and semicircular canals.", "oido-nariz-y-garganta/anatomia-del-oido"),
          ("nariz", "Anatomía de la nariz", "Anatomy of the nose", "Tabique, cornetes y meatos, senos paranasales, coanas y nasofaringe.", "Septum, turbinates and meatuses, paranasal sinuses, choanae and nasopharynx.", "oido-nariz-y-garganta/anatomia-de-la-nariz-y-los-senos-paranasales"),
          ("laringe", "Anatomía de la laringe", "Anatomy of the larynx", "Cartílagos, epiglotis, cuerdas vocales falsas y verdaderas, glotis y tráquea.", "Cartilages, epiglottis, false and true vocal cords, glottis and trachea.", "oido-nariz-y-garganta/anatomia-de-la-laringe")]


def img_file(base):
    """Archivo real de assets/img/<base>.<ext> (png, jpg, webp o svg) o None: el build no falla si aún no está."""
    import glob
    for ext in ("png", "jpg", "webp", "svg"):
        if glob.glob(os.path.join(ROOT, "assets", "img", f"{base}.{ext}")):
            return f"{base}.{ext}"
    return None


def img_wh(fn, default=None):
    if not fn:
        return default
    fp = os.path.join(ROOT, "assets", "img", fn)
    try:
        if fn.endswith(".svg"):
            head = open(fp, encoding="utf-8").read(4000)
            m = re.search(r'viewBox="\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)', head)
            return (round(float(m.group(1))), round(float(m.group(2)))) if m else default
        from PIL import Image
        with Image.open(fp) as im:
            return im.size
    except Exception:
        return default


def ear_credit(lang):
    """Crédito del esquema del oído desde tools/ilustraciones/creditos.json (si existe)."""
    fp = os.path.join(ROOT, "tools", "ilustraciones", "creditos.json")
    if not os.path.exists(fp):
        return ""
    try:
        data = json.load(open(fp, encoding="utf-8"))
    except Exception:
        return ""
    items = data if isinstance(data, list) else ([data] if isinstance(data, dict) and ("artist" in data or "file" in data) else
                                                 [dict(v, file=v.get("file", k)) if isinstance(v, dict) else {} for k, v in data.items()] if isinstance(data, dict) else [])
    pick = None
    for it in items:
        if isinstance(it, dict) and re.search(r"oido|ear", json.dumps(it, ensure_ascii=False), re.I):
            pick = it
            if re.search(r"oido-(es|en)", str(it.get("file", ""))):
                break
    if not pick or not (pick.get("artist") or pick.get("license")):
        return ""
    es = lang == "es"
    art, lic, lic_u, page = (str(pick.get(k, "") or "") for k in ("artist", "license", "license_url", "page"))
    lic_h = f'<a href="{esc(lic_u)}" target="_blank" rel="license noopener">{esc(lic)}</a>' if lic_u else esc(lic)
    src = f' · <a href="{esc(page)}" target="_blank" rel="noopener">{"original" if es else "original"}</a>' if page else ""
    tail = " · rótulos y animación de Orlpedia" if es else " · labels and animation by Orlpedia"
    return f'<p class="ocredit">{"Esquema" if es else "Diagram"}: {esc(art)}{(" · " + lic_h) if lic else ""}{src}{tail}</p>'


def home(lang, g, allsec):
    E = g["esc"]
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    path = "" if es else "en/"
    r = "./" if es else "../"
    S_EN = dict((a[0], b[0]) for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"]["en"]))
    ES_ITEMS = {sec: {i["slug"] for i in its} for sec, its in g["ALLSEC_ES"].items()}
    cat = catalogo()
    row_of = {(row[0], row[3]): row for row in cat}
    count = lambda sec: sum(1 for row in cat if row[0] == sec)
    from urllib.parse import quote

    def link(ses, slug):
        """(url relativa desde la portada, solo en español) o (None, False) si la ficha aún no está publicada."""
        es_ok = slug in ES_ITEMS.get(ses, set())
        if es:
            return (f"{ses}/{slug}/", False) if es_ok else (None, False)
        en = g["PAIR"].get(f"{ses}/{slug}/")
        if en and en.split("/")[0] in g["avail"]("en"):
            return en, False
        return (f"../{ses}/{slug}/", True) if es_ok else (None, False)

    S_MENU = {a[0]: b[2] for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"][lang])}

    def sec_url(ses):
        """Índice de la sección; si aún no tiene fichas, el buscador con su nombre (nunca un enlace roto)."""
        if es and ses in g["avail"]("es"):
            return f"{ses}/"
        if not es and S_EN[ses] in g["avail"]("en"):
            return f"{S_EN[ses]}/"
        if not es and ses in g["avail"]("es"):
            return f"../{ses}/"
        return ("buscar/?q=" if es else "search/?q=") + quote(S_MENU[ses])

    def row(ref):
        ses, slug = ref.split("/")
        rw = row_of.get((ses, slug))
        if rw is None:
            raise KeyError(f"Portada: {ref} no está en CATALOGO.txt")
        return rw

    def href(ref):
        """Ficha del catálogo («sección/slug»); si aún no está publicada, el buscador con su título."""
        rw = row(ref)
        u, _ = link(rw[0], rw[3])
        return u or ("buscar/?q=" if es else "search/?q=") + quote(rw[5] if es else rw[6])

    def title(ref):
        rw = row(ref)
        return rw[5] if es else rw[6]

    def alink(ref, text=None, cls=""):
        rw = row(ref)
        u, es_only = link(rw[0], rw[3])
        c = f' class="{cls}"' if cls else ""
        t = E(text or title(ref))
        if u:
            return f'<a{c} href="{u}"' + (' hreflang="es"' if es_only else "") + f'>{t}' + (' <small>(ES)</small>' if es_only else "") + '</a>'
        return f'<a{c} href="{href(ref)}">{t}</a>'

    def topic(rw):
        return alink(f"{rw[0]}/{rw[3]}", cls="otopic")

    # ----- cifras calculadas del catálogo -----
    groups = {}
    for rw in cat:
        groups.setdefault(f"{rw[0]}|{rw[7]}", []).append(rw)
    n_all = len(cat)
    n_secs = len(g["SECTIONS"]["es"])
    n_enf, n_sin, n_aud, n_pru, n_tra, n_far, n_urg = (count(s) for s in ("enfermedades", "sintomas", "audiologia", "pruebas", "tratamientos", "farmacos", "urgencias"))
    n_orl, n_his, n_per = (count(s) for s in ("oido-nariz-y-garganta", "historia", "personajes"))
    n_area = {a: sum(len(groups[k]) for k in ks) for a, ks in AREAS.items()}

    def card(key):
        rows = groups[key]
        ses, ge = key.split("|")
        d = GROUP_DESC.get(key, ("", ""))
        h = L(d[2], d[3]) if len(d) > 2 else L(ge, rows[0][8])
        sec_name = S_MENU[ses]
        return (f'<article class="ocard"><div class="ocardtop"><span class="otag">{E(sec_name)}</span><span class="ocnt">{len(rows)}</span></div>'
                f'<h3>{E(h)}</h3><p>{E(L(d[0], d[1]))}</p><div class="otopics">{"".join(topic(rw) for rw in rows)}</div></article>')

    # ----- héroe con el esquema animado del oído -----
    chips = [("Sordera súbita", "Sudden hearing loss", "enfermedades/hipoacusia-subita"), ("Acúfenos", "Tinnitus", "enfermedades/acufenos"),
             ("Vértigo posicional", "Positional vertigo", "enfermedades/vertigo-posicional-paroxistico-benigno"), ("Otitis media", "Otitis media", "enfermedades/otitis-media-aguda"),
             ("Sinusitis", "Sinusitis", "enfermedades/rinosinusitis-aguda"), ("Ronquera", "Hoarseness", "sintomas/ronquera"), ("Audífonos", "Hearing aids", "audiologia/audifonos-tipos-y-adaptacion")]
    chips_h = "".join(f'<a href="{href(ref)}">{E(L(a, b))}</a>' for a, b, ref in chips)
    PARTS = [("Oído externo: pabellón y conducto", "Outer ear: pinna and canal", "oido-nariz-y-garganta/anatomia-del-oido"),
             ("Tímpano y huesecillos", "Eardrum and ossicles", "oido-nariz-y-garganta/como-oimos-del-sonido-al-cerebro"),
             ("Cóclea: cómo oímos", "Cochlea: how we hear", "oido-nariz-y-garganta/como-oimos-del-sonido-al-cerebro"),
             ("Canales semicirculares y vestíbulo", "Semicircular canals and vestibule", "oido-nariz-y-garganta/el-sistema-vestibular-y-el-equilibrio"),
             ("Trompa de Eustaquio", "Eustachian tube", "oido-nariz-y-garganta/la-trompa-de-eustaquio"),
             ("Nervio facial", "Facial nerve", "oido-nariz-y-garganta/el-nervio-facial")]
    legend = "".join(f'<li>{alink(ref, L(a, b))}</li>' for a, b, ref in PARTS)
    ear = img_file(f"oido-{lang}")
    ear_still = img_file(f"oido-{lang}-fijo") or ear
    ear_alt = L("Esquema animado del oído humano en corte: oído externo con el pabellón y el conducto auditivo, oído medio con el tímpano, los huesecillos y la trompa de Eustaquio, y oído interno con la cóclea, el vestíbulo, los canales semicirculares y el nervio vestibulococlear. La animación muestra las ondas sonoras entrando por el conducto y la vibración del tímpano.",
                "Animated cross-section of the human ear: the outer ear with the pinna and ear canal, the middle ear with the eardrum, ossicles and Eustachian tube, and the inner ear with the cochlea, vestibule, semicircular canals and vestibulocochlear nerve. The animation shows sound waves entering the canal and the eardrum vibrating.")
    zoom_t = L("Anatomía del oído humano", "Anatomy of the human ear")
    if ear:
        w, h = img_wh(ear, (600, 420))
        ear_img = (f'<div class="oear-bg"><img src="{r}assets/img/{ear}" data-still="{r}assets/img/{ear_still}" width="{w}" height="{h}" alt="{E(ear_alt)}" fetchpriority="high" decoding="async">'
                   f'<div class="oear-ctl"><button type="button" data-a11y="rm" aria-pressed="false">{L("Detener animación", "Stop animation")}</button>'
                   f'<button type="button" data-zoom="{r}assets/img/{ear}" data-zoom-still="{r}assets/img/{ear_still}" data-zoom-title="{E(zoom_t)}" data-zoom-alt="{E(ear_alt)}">{L("Ampliar esquema", "Enlarge diagram")}</button></div></div>')
    else:
        ear_img = ""
    fig = (f'<figure class="oear{"" if ear else " noimg"}">{ear_img}'
           f'<figcaption><span class="eyebrow">{L("Anatomía del oído", "Anatomy of the ear")}</span><strong>{L("Del sonido al cerebro.", "From sound to the brain.")}</strong>'
           f'<p>{L("El pabellón y el conducto recogen el sonido; el tímpano y los huesecillos lo amplifican, y la cóclea lo convierte en impulsos nerviosos. Al lado, el vestíbulo y los canales semicirculares informan al cerebro de la posición y el movimiento de la cabeza.", "The pinna and ear canal collect sound; the eardrum and ossicles amplify it, and the cochlea turns it into nerve impulses. Next to it, the vestibule and semicircular canals tell the brain where the head is and how it moves.")}</p>'
           f'<p class="olegh">{L("Partes del oído", "Parts of the ear")}</p><ol class="oear-legend">{legend}</ol>{ear_credit(lang)}</figcaption></figure>')
    stats = [(str(n_all), L(f"fichas en {n_secs} secciones, en español y en inglés", f"articles in {n_secs} sections, in Spanish and English")),
             (str(n_enf), L("enfermedades de oído, nariz, garganta y cuello", "ear, nose, throat and neck conditions")),
             (str(n_aud), L("temas de audiología y rehabilitación", "audiology and rehabilitation topics")),
             (f"{n_pru} + {n_tra}", L("pruebas y tratamientos", "tests and treatments"))]
    stats_h = "".join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in stats)
    hero = (f'<section class="ohero" id="inicio"><div class="wrap"><div class="ohero-grid"><div><p class="eyebrow">{L("Conocimiento médico · Adultos e infancia", "Medical knowledge · Adults and children")}</p>'
            f'<h1>{L("Escuchar. Respirar.<br><em>Hablar y tragar.</em>", "Hear. Breathe.<br><em>Speak and swallow.</em>")}</h1>'
            f'<p class="olead">{L("Toda la otorrinolaringología, organizada en tres grandes áreas. Enfermedades, exploraciones, tratamientos y rehabilitación para profesionales, estudiantes y personas que quieren comprender su salud, con fuentes científicas citadas.", "Otolaryngology organised into three major areas. Conditions, investigations, treatments and rehabilitation for professionals, students and anyone seeking to understand their health, with cited scientific sources.")}</p>'
            f'<form class="search" id="hero-search" role="search"><label class="olabel" for="hero-q">{L("¿Qué quieres comprender?", "What would you like to understand?")}</label>'
            f'<div class="osearch"><input id="hero-q" type="search" placeholder="{L("Buscar una enfermedad, una prueba o un tratamiento…", "Search for a condition, test or treatment…")}" autocomplete="off"><button type="submit">{L("Buscar", "Search")}</button></div></form>'
            f'<div class="ochips">{chips_h}</div>'
            f'<div class="oa11y" role="group" aria-label="{L("Lectura accesible", "Accessible reading")}"><span class="oa11y-t"><b aria-hidden="true">Aa</b> {L("Lectura accesible", "Accessible reading")}</span>'
            f'<button type="button" data-a11y="fs-" aria-label="{L("Reducir el texto", "Smaller text")}">A−</button><span class="a11yv" aria-live="polite">100 %</span><button type="button" data-a11y="fs+" aria-label="{L("Aumentar el texto", "Larger text")}">A+</button>'
            f'<button type="button" data-a11y="hc" aria-pressed="false">{L("Alto contraste", "High contrast")}</button><button type="button" data-a11y="rm" aria-pressed="false">{L("Detener animaciones", "Stop animations")}</button></div>'
            f'<p class="onote">{L("Información para comprender y decidir con tu profesional. No diagnostica ni sustituye una exploración ni una audiometría: un test de audición en el móvil no sustituye la otoscopia.", "Information to support understanding and shared decisions. It does not diagnose and does not replace an examination or a hearing test: a phone hearing app is no substitute for otoscopy.")}</p></div>'
            f'{fig}</div><div class="ostats">{stats_h}</div></div></section>')

    # ----- tres portales -----
    PORT = [("ear", "O", L("Otología", "Otology"), L("Oído<br>y equilibrio", "Ear<br>and balance"), L("Audición, acúfenos, vértigo y rehabilitación auditiva.", "Hearing, tinnitus, vertigo and hearing rehabilitation."), L("Explorar oído y equilibrio", "Explore ear and balance"), "#oido", n_area["oido"]),
            ("nose", "R", L("Rinología", "Rhinology"), L("Nariz y senos<br>paranasales", "Nose<br>and sinuses"), L("Respiración nasal, alergia, sinusitis y olfato.", "Nasal breathing, allergy, sinusitis and smell."), L("Explorar nariz y senos", "Explore nose and sinuses"), "#nariz", n_area["nariz"]),
            ("throat", "L", L("Laringología", "Laryngology"), L("Garganta, voz<br>y laringe", "Throat, voice<br>and larynx"), L("Faringe, amígdalas, voz, deglución y vía aérea.", "Pharynx, tonsils, voice, swallowing and airway."), L("Explorar garganta y voz", "Explore throat and voice"), "#garganta", n_area["garganta"])]
    portals = '<div class="wrap"><div class="oportals">' + "".join(
        f'<a class="oportal {c}" href="{u}" data-letter="{lt}"><div><span class="eyebrow">{ey}</span><h2>{h}</h2><p>{p}</p></div><strong>{s} · {n} {L("fichas", "articles")}</strong></a>' for c, lt, ey, h, p, s, u, n in PORT) + '</div>'
    alert = (f'<div class="oalert" id="urgente"><strong>{L("La pérdida súbita de audición necesita atención inmediata.", "Sudden hearing loss needs immediate medical attention.")}</strong>'
             f'<p>{L("No esperes a completar una búsqueda en internet si pierdes audición de forma repentina: se valora en horas, no en semanas. También son urgencias la dificultad para respirar o el estridor, el babeo o no poder tragar, un sangrado nasal que no cede, la sospecha de que un niño ha tragado una pila de botón y el vértigo con síntomas neurológicos: llama al 112. Esta web no hace triaje.", "Do not delay seeking care to finish an internet search if you suddenly lose hearing: it needs assessment within hours, not weeks. Difficulty breathing or stridor, drooling or being unable to swallow, a nosebleed that will not stop, a child who may have swallowed a button battery and vertigo with neurological symptoms are emergencies too: call 112 in Europe or your local emergency number. This site does not triage.")}</p>'
             f'<p class="olinks">{alink("urgencias/sordera-subita-urgencia-auditiva")} · {alink("urgencias/pila-de-boton-y-imanes-en-ninos")} · {alink("urgencias/vertigo-agudo-cuando-es-un-ictus")} · '
             f'<a href="{sec_url("urgencias")}">{L(f"Las {n_urg} urgencias ORL →", f"All {n_urg} ENT emergencies →")}</a> · '
             f'<a href="{L("https://www.nidcd.nih.gov/es/espanol/sordera-subita", "https://www.nidcd.nih.gov/health/sudden-deafness")}" target="_blank" rel="noopener">{L("NIDCD: sordera súbita ↗", "NIDCD: sudden deafness ↗")}</a></p></div></div>')

    # ----- anatomía en tres láminas -----
    plates_h = ""
    for part, ta, tb, da, db, ref in PLATES:
        fn = img_file(f"anatomia-{part}-{lang}")
        t = L(ta, tb)
        alt = L(f"Lámina ilustrada de la {ta[0].lower() + ta[1:]}, con sus estructuras rotuladas en castellano.", f"Illustrated plate of the {tb[0].lower() + tb[1:]}, with its structures labelled in English.")
        if fn:
            w, h = img_wh(fn, (940, 1100))
            im = (f'<div class="oplate-wrap"><a class="oplate-img" href="{href(ref)}"><img src="{r}assets/img/{fn}" width="{w}" height="{h}" alt="{E(alt)}" loading="lazy" decoding="async"></a>'
                  f'<button type="button" class="ozoombtn" data-zoom="{r}assets/img/{fn}" data-zoom-title="{E(t)}" data-zoom-alt="{E(alt)}">{L("Ampliar lámina", "Enlarge plate")}</button></div>')
        else:
            im = ""
        plates_h += (f'<figure class="oplate{"" if fn else " noimg"}">{im}<figcaption><h3>{alink(ref, t)}</h3><p>{E(L(da, db))}</p>'
                     f'<p class="ocredit">{L("Ilustración: Orlpedia", "Illustration: Orlpedia")}</p></figcaption></figure>')
    laminas = (f'<section class="osec" id="anatomia"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Atlas · Cómo funcionan", "Atlas · How they work")}</p><h2>{L("Anatomía en tres láminas.", "Anatomy in three plates.")}</h2></div>'
               f'<p>{L("Oído, nariz y laringe dibujados con sus estructuras principales. Pulsa una lámina para leer su ficha de anatomía o amplíala para verla con detalle.", "Ear, nose and larynx drawn with their main structures. Select a plate to read its anatomy article or enlarge it to see the detail.")}</p></div>'
               f'<div class="oplates">{plates_h}</div><p class="omore"><a href="{sec_url("oido-nariz-y-garganta")}">{L(f"Las {n_orl} fichas de cómo funcionan el oído, la nariz y la garganta →", f"All {n_orl} articles on how the ear, nose and throat work →")}</a></p></div></section>')
    zoom_dlg = (f'<dialog class="ozoom" id="ozoom-dlg" aria-label="{L("Imagen ampliada", "Enlarged image")}"><div class="ozoom-bar"><span>{E(zoom_t)}</span>'
                f'<a href="#" target="_blank" rel="noopener">{L("Abrir en pestaña nueva", "Open in a new tab")}</a><button type="button" data-a11y="rm" aria-pressed="false">{L("Detener animación", "Stop animation")}</button>'
                f'<button type="button" data-close>{L("Cerrar ✕", "Close ✕")}</button></div><img src="" alt=""></dialog>')

    # ----- las tres áreas -----
    def area(aid, label, h2, intro, sym_note, foot, how):
        cards = "".join(card(k) for k in AREAS[aid])
        foot_h = " · ".join(alink(ref, L(a, b)) for a, b, ref in foot)
        return (f'<section class="osec oarea-{aid}" id="{aid}"><div class="wrap"><div class="ohead"><div><span class="oalabel">{label}</span><h2>{h2}</h2></div><p>{intro}</p></div>'
                f'<div class="ogrid2">{cards}</div><p class="oafoot">{foot_h} · {alink(how, L("Cómo funciona →", "How it works →"))}</p></div></section>')
    oido = area("oido", L("Otología · Audiología · Otoneurología", "Otology · Audiology · Neurotology"), L("Oído y equilibrio", "Ear and balance"),
                L("Desde el conducto auditivo hasta el sistema vestibular. Cuatro bloques para distinguir las enfermedades del oído, la pérdida auditiva y los trastornos del equilibrio, y los síntomas que llevan a consultar.", "From the ear canal to the vestibular system. Four blocks separating ear disorders, hearing loss and balance disorders, plus the symptoms that bring people to the clinic."), "",
                [("Audiometría", "Audiometry", "pruebas/audiometria-tonal-liminar"), ("Timpanometría", "Tympanometry", "pruebas/timpanometria-y-reflejo-estapedial"), ("Implante coclear", "Cochlear implant", "audiologia/implante-coclear-en-adultos"), ("Rehabilitación vestibular", "Vestibular rehabilitation", "audiologia/rehabilitacion-vestibular")],
                "oido-nariz-y-garganta/anatomia-del-oido")
    nariz = area("nariz", L("Rinología · Olfato · Base del cráneo", "Rhinology · Smell · Skull base"), L("Nariz y senos paranasales", "Nose and paranasal sinuses"),
                 L("Una sección independiente para la respiración nasal, la inflamación nasosinusal, el olfato y la rinología avanzada.", "A dedicated section for nasal breathing, sinonasal inflammation, smell and advanced rhinology."), "",
                 [("Endoscopia nasal", "Nasal endoscopy", "pruebas/endoscopia-nasal"), ("Olfatometría", "Smell testing", "pruebas/pruebas-de-olfato"), ("Tratamiento médico", "Medical treatment", "farmacos/corticoides-intranasales"), ("Cirugía endoscópica", "Endoscopic surgery", "tratamientos/cirugia-endoscopica-nasosinusal")],
                 "oido-nariz-y-garganta/anatomia-de-la-nariz-y-los-senos-paranasales")
    garganta = area("garganta", L("Faringología · Laringología · Deglución", "Pharyngology · Laryngology · Swallowing"), L("Garganta, voz y laringe", "Throat, voice and larynx"),
                    L("Faringe y amígdalas, producción de la voz, protección de la vía aérea y deglución. La infancia, el cuello y el sueño tienen su propio espacio más abajo.", "Pharynx and tonsils, voice production, airway protection and swallowing. Childhood, the neck and sleep have their own space further down."), "",
                    [("Laringoscopia", "Laryngoscopy", "pruebas/nasofibrolaringoscopia"), ("Estroboscopia", "Stroboscopy", "pruebas/videolaringoestroboscopia"), ("Estudio de la deglución", "Swallowing assessment", "pruebas/evaluacion-endoscopica-de-la-deglucion"), ("Logopedia", "Speech and language therapy", "audiologia/logopedia-que-hace-y-cuando")],
                    "oido-nariz-y-garganta/anatomia-de-la-laringe")

    # ----- una especialidad conectada (banda oscura) -----
    trans = (f'<section class="osec odark" id="transversal"><div class="wrap"><div class="ohead"><div><span class="oalabel">{L("Más allá de las tres áreas", "Across the three areas")}</span><h2>{L("Una especialidad<br>conectada.", "A connected<br>specialty.")}</h2></div>'
             f'<p>{L("Cabeza y cuello, ORL infantil, sueño y rehabilitación se relacionan con las tres secciones. Aquí tienen un espacio propio, sin perder sus conexiones anatómicas.", "Head and neck, paediatric ENT, sleep and rehabilitation connect all three areas. They also have a dedicated space here, without losing their anatomical links.")}</p></div>'
             f'<div class="ogrid2">{"".join(card(k) for k in AREAS["transversal"])}</div></div></section>')

    # ----- audiología y rehabilitación: sección propia -----
    who = [(L("Otorrinolaringólogo", "ENT specialist"), L("Médico especialista: diagnostica y trata, con medicamentos o cirugía, el oído, la nariz, la garganta y el cuello.", "A medical specialist who diagnoses and treats the ear, nose, throat and neck, with medicines or surgery.")),
           (L("Audioprotesista y audiólogo", "Audiologist and hearing aid dispenser"), L("Mide la audición para adaptar audífonos, los ajusta y acompaña su uso; sus funciones dependen del país.", "Tests hearing to fit hearing aids, adjusts them and supports their use; roles depend on the country.")),
           (L("Logopeda", "Speech and language therapist"), L("Voz, habla, lenguaje y deglución: evaluación y rehabilitación, también tras un implante o una laringectomía.", "Voice, speech, language and swallowing: assessment and rehabilitation, including after an implant or laryngectomy.")),
           (L("Fisioterapeuta vestibular", "Vestibular physiotherapist"), L("Ejercicios para compensar un oído interno dañado y recuperar el equilibrio y la confianza al moverse.", "Exercises to compensate for a damaged inner ear and regain balance and confidence when moving.")),
           (L("Atención primaria", "Primary care"), L("Otoscopia, primeras pruebas, revisión de fármacos ototóxicos, signos de alarma y derivación a tiempo.", "Otoscopy, first tests, review of ototoxic drugs, warning signs and timely referral."))]
    who_h = "".join(f'<div><b>{E(a)}</b>{E(b)}</div>' for a, b in who)
    aud_rows = groups["audiologia|Audición y rehabilitación auditiva"]
    audio = (f'<section class="osec oaud" id="audiologia"><div class="wrap oaud-layout"><div><p class="eyebrow">{L("Sección propia · Audiología y rehabilitación", "A section of its own · Audiology and rehabilitation")}</p>'
             f'<h2>{L("Oír mejor,<br>vivir mejor.", "Hear better,<br>live better.")}</h2>'
             f'<p class="olead">{L(f"{n_aud} fichas sobre lo que ocurre después del diagnóstico: el cribado del recién nacido, los grados de pérdida, los audífonos y los implantes, la terapia sonora de los acúfenos, la comunidad sorda y la rehabilitación de la voz, la deglución y el equilibrio.", f"{n_aud} articles on what happens after diagnosis: newborn screening, degrees of hearing loss, hearing aids and implants, sound therapy for tinnitus, the Deaf community and rehabilitation of voice, swallowing and balance.")}</p>'
             f'<p class="oactions"><a class="obtn primary" href="{sec_url("audiologia")}">{L("Ir a Audiología y rehabilitación", "Go to Audiology and rehabilitation")}</a> <a class="obtn" href="{href("oido-nariz-y-garganta/otorrinolaringologia-audiologia-logopedia-y-atencion-primaria-quien-hace-que")}">{L("Quién hace qué", "Who does what")}</a></p></div>'
             f'<div><div class="ocard oaudcard"><div class="ocardtop"><span class="otag">{E(S_MENU["audiologia"])}</span><span class="ocnt">{len(aud_rows)}</span></div><h3>{E(L("Audición y rehabilitación auditiva", aud_rows[0][8]))}</h3>'
             f'<div class="otopics two">{"".join(topic(rw) for rw in aud_rows)}</div></div><div class="owho">{who_h}</div></div></div></section>')

    # ----- urgencias -----
    urg_h = "".join(f'<a href="{href(f"{rw[0]}/{rw[3]}")}"><span>{i:02d}</span><strong>{E(rw[5] if es else rw[6])} →</strong></a>' for i, rw in enumerate(groups["urgencias|Urgencias ORL"], 1))
    urg = (f'<section class="osec" id="urgencias"><div class="wrap"><div class="ohead"><div><span class="oalabel">{L("Urgencias", "Emergencies")}</span><h2>{L("Cuándo ir ya.", "When to go now.")}</h2></div>'
           f'<p>{L("Qué hacer y qué no hacer mientras llega la ayuda. No clasifican la gravedad de tu caso: ante la duda, urgencias o 112.", "What to do and what not to do while help arrives. They do not grade the severity of your case: if in doubt, go to A&E or call emergency services.")}</p></div>'
           f'<div class="oroutes">{urg_h}</div></div></section>')

    # ----- pruebas y tratamientos -----
    pru = (f'<section class="osec" id="pruebas"><div class="wrap"><div class="ointro"><span class="oalabel">{L("Diagnóstico", "Diagnosis")}</span><h2>{L("Ver, escuchar y medir.", "Look, listen and measure.")}</h2>'
           f'<p>{L(f"Exploración clínica, audiología, pruebas del equilibrio, endoscopia e imagen. {n_pru} fichas para comprender qué estudia cada exploración, cómo se prepara y qué no permite concluir.", f"Clinical examination, audiology, balance tests, endoscopy and imaging. {n_pru} articles explaining what each investigation looks at, how to prepare and what it cannot tell you.")}</p></div>'
           f'<div class="ocard otopics two">{"".join(topic(rw) for rw in cat if rw[0] == "pruebas")}</div><p class="omore"><a href="{sec_url("pruebas")}">{L("Todas las pruebas →", "All tests →")}</a></p></div></section>')
    tra = (f'<section class="osec" id="tratamientos"><div class="wrap"><div class="ointro"><span class="oalabel">{L("Tratamiento y rehabilitación", "Treatment and rehabilitation")}</span><h2>{L("De la indicación<br>a la recuperación.", "From clinical indication<br>to recovery.")}</h2>'
           f'<p>{L(f"Fármacos, dispositivos, cirugía y terapias de rehabilitación. Cada una de las {n_tra} fichas de tratamientos y {n_far} de fármacos explica indicaciones, alternativas, riesgos y seguimiento, con bibliografía.", f"Medicines, devices, surgery and rehabilitation therapies. Each of the {n_tra} treatment and {n_far} medicine articles explains indications, alternatives, risks and follow-up, with references.")}</p></div>'
           f'<div class="ocard otopics two">{"".join(topic(rw) for rw in cat if rw[0] == "tratamientos")}</div>'
           f'<h3 class="osub">{E(S_MENU["farmacos"])}</h3><div class="ocard otopics two">{"".join(topic(rw) for rw in cat if rw[0] == "farmacos")}</div>'
           f'<p class="onotice">{L("Las fichas no dan pautas, dosis ni indicaciones individualizadas: remiten a la ficha técnica y a tu profesional. Los antibióticos, solo cuando están indicados.", "The articles give no individual prescriptions, doses or treatment indications: they refer you to the product information and your clinician. Antibiotics only when they are indicated.")}</p>'
           f'<p class="omore"><a href="{sec_url("tratamientos")}">{L("Todos los tratamientos →", "All treatments →")}</a> · <a href="{sec_url("farmacos")}">{L("Todos los fármacos →", "All medicines →")}</a></p></div></section>')

    # ----- Medpedia: banda azul a todo el ancho -----
    ex_ok = ("examenes" if es else "exams") in g["avail"](lang)
    free = f'<a class="obtn mpfree" href="{"examenes/" if es else "exams/"}">{L("Probar 5 preguntas gratis", "Try 5 free questions")}</a>' if ex_ok else ""
    mp_p = (L("Prueba gratis 5 preguntas aquí. ", "Try 5 free questions here. ") if ex_ok else "") + L(
        "En Medpedia tienes 5 exámenes completos de otorrinolaringología, de 200 preguntas cada uno, con la explicación de cada respuesta, las fichas para repasar y el resultado en PDF. La suscripción anual de 45 € incluye todas las especialidades de la red de enciclopedias médicas.",
        "Medpedia has 5 full otolaryngology exams, 200 questions each, with an explanation for every answer, the articles to revise and a PDF result. The €45 annual subscription covers every specialty in the medical encyclopedia network.")
    aprender = (f'<section class="ompfull" id="aprender"><div class="wrap ompband"><p class="eyebrow">{L("Aprende haciendo exámenes · Medpedia", "Learn by doing exams · Medpedia")}</p><h2>{L("Estudia otorrinolaringología con 1.000 preguntas tipo test", "Study otolaryngology with 1,000 multiple-choice questions")}</h2>'
                f'<p>{E(mp_p)}</p><p class="ompbtns">{free}<a class="obtn mpgo" href="https://medpedia.net/cuenta/?banco=otorrinolaringologia" target="_blank" rel="noopener">{L("Ver los 5 exámenes de 200 preguntas en Medpedia ↗", "See the 5 exams of 200 questions on Medpedia ↗")}</a></p>'
                f'<p class="mini">{L("Sin promesas de acreditación oficial. Las preguntas no sustituyen el temario de ningún examen oficial (MIR, EIR u otros).", "No claim of official accreditation. The questions do not replace the syllabus of any official examination.")}</p></div></section>')

    # ----- historia y personajes: cronología breve -----
    TL = [("1854", "Manuel García ve sus propias cuerdas vocales con un pequeño espejo y un rayo de sol: nace el laringoscopio.", "Manuel García sees his own vocal folds with a small mirror and sunlight: the laryngoscope is born.", ["historia/el-laringoscopio-y-manuel-garcia", "personajes/manuel-garcia"]),
          ("1873", "Adam Politzer dirige en Viena la primera clínica universitaria de otología y difunde la insuflación del oído medio.", "Adam Politzer heads the first university ear clinic in Vienna and popularises middle-ear inflation.", ["personajes/adam-politzer", "historia/historia-de-la-otorrinolaringologia"]),
          ("1914", "Robert Bárány recibe el Nobel de Medicina por sus estudios del aparato vestibular.", "Robert Bárány is awarded the Nobel Prize in Medicine for his work on the vestibular apparatus.", ["personajes/robert-barany"]),
          ("1921", "Nylén opera por primera vez el oído con un microscopio: empieza la microcirugía otológica.", "Nylén first operates on the ear with a microscope: otological microsurgery begins.", ["historia/historia-de-la-cirugia-del-oido-y-el-microscopio-quirurgico"]),
          ("1961-1978", "William House implanta los primeros electrodos cocleares y Graeme Clark, el primer implante multicanal.", "William House implants the first cochlear electrodes and Graeme Clark the first multichannel implant.", ["historia/historia-del-implante-coclear", "personajes/william-house", "personajes/graeme-clark"]),
          ("1970-1990", "Messerklinger y Stammberger desarrollan y difunden la cirugía endoscópica nasosinusal.", "Messerklinger and Stammberger develop and spread endoscopic sinus surgery.", ["historia/historia-de-la-cirugia-endoscopica-nasosinusal", "personajes/walter-messerklinger", "personajes/heinz-stammberger"]),
          ("2024", "La terapia génica del gen OTOF devuelve audición a niños con sordera congénita en los primeros ensayos.", "OTOF gene therapy restores hearing to children with congenital deafness in the first trials.", ["novedades/terapia-genica-para-la-sordera"])]
    tl_h = "".join(f'<li><time>{y}</time><p>{E(L(a, b))}</p><p class="otl-l">' + " · ".join(alink(x) for x in refs) + '</p></li>' for y, a, b, refs in TL)
    historia = (f'<section class="osec ohist" id="historia"><div class="wrap"><div class="ohead"><div><span class="oalabel">{L("Historia y personajes", "History and people")}</span><h2>{L("De un espejo y un rayo de sol<br>a la terapia génica.", "From a mirror and a ray of sunlight<br>to gene therapy.")}</h2></div>'
                f'<p>{L("Siglo y medio de otorrinolaringología en siete momentos. Cada uno enlaza con su historia y con las personas que lo hicieron posible.", "A century and a half of otolaryngology in seven moments. Each one links to its history and to the people who made it possible.")}</p></div>'
                f'<ol class="otl">{tl_h}</ol><p class="omore"><a href="{sec_url("historia")}">{L(f"Las {n_his} fichas de historia →", f"All {n_his} history articles →")}</a> · <a href="{sec_url("personajes")}">{L(f"Los {n_per} personajes →", f"All {n_per} people →")}</a></p></div></section>')

    # ----- guías y fuentes · cómo está hecha cada ficha -----
    res_h = "".join(f'<a class="ores1" href="{u}" target="_blank" rel="noopener"><strong>{E(n)} ↗</strong><span>{E(L(a, b))}</span></a>' for n, a, b, u in SOURCES)
    steps = [(L("Comprender", "Understand"), L("Definición, anatomía, epidemiología y mecanismos.", "Definition, anatomy, epidemiology and mechanisms.")),
             (L("Evaluar", "Assess"), L("Síntomas, exploración, diagnóstico diferencial, pruebas y cuándo derivar.", "Symptoms, examination, differential diagnosis, tests and when to refer.")),
             (L("Tratar y acompañar", "Treat and support"), L("Opciones terapéuticas, rehabilitación, seguimiento y educación, sin pautas individuales.", "Treatment options, rehabilitation, follow-up and education, without individual regimens.")),
             (L("Documentar y revisar", "Document and review"), L("Autor, fuentes enlazadas, fecha real de actualización y estado de la revisión clínica independiente.", "Author, linked sources, genuine update date and status of independent clinical review."))]
    steps_h = "".join(f'<div class="ostep"><strong>{E(a)}</strong><p>{E(b)}</p></div>' for a, b in steps)
    guias = (f'<section class="osec" id="guias"><div class="wrap ogrid2"><div><span class="oalabel">{L("Biblioteca científica", "Scientific library")}</span><h2>{L("Guías y fuentes<br>para consultar.", "Guidelines and sources<br>to consult.")}</h2>'
             f'<p class="omuted">{L("Acceso directo a sociedades y organismos de referencia. Comprueba en cada documento su fecha, población y posibles actualizaciones. Los enlaces no implican aval ni colaboración.", "Direct access to specialist societies and reference organisations. Check each document’s date, target population and updates. Links do not imply endorsement or collaboration.")}</p>'
             f'{res_h}<p class="omore"><a href="{sec_url("guias")}">{L("Guías y sociedades científicas →", "Guidelines and scientific societies →")}</a> · <a href="{g["PROJECT"][lang][2][0]}/">{L("Todas las fuentes →", "All sources →")}</a></p></div>'
             f'<div><span class="oalabel">{L("Cómo está hecha cada ficha", "How every article is built")}</span><h2>{L("Un modelo editorial<br>para cada tema.", "An editorial model<br>for every topic.")}</h2><div class="osteps">{steps_h}</div></div></div></section>')

    # ----- blog y preguntas frecuentes -----
    posts = blog_posts(lang, g)[:3]
    bl = "".join(f'<a class="ocard" href="blog/{p["slug"]}/"><span class="otag">{g["fdate"](p["date"], lang)}</span><h3>{E(p["title"])}</h3><p>{E(p["desc"])}</p></a>' for p in posts)
    bl = (f'<section class="osec" id="blog"><div class="wrap"><div class="ohead"><div><span class="oalabel">Blog</span><h2>{L("Para leer con calma.", "Worth reading slowly.")}</h2></div>'
          f'<p>{L("Entradas sobre temas de actualidad en oído, nariz y garganta, con sus fuentes.", "Posts on topical ear, nose and throat questions, with their sources.")}</p></div><div class="ocards3">{bl}</div>'
          f'<p class="omore"><a href="blog/">{L("Todas las entradas →", "All posts →")}</a></p></div></section>') if bl else ""
    faq_rows = [rw for rw in cat if rw[0] == "preguntas-frecuentes"]
    faq = (f'<section class="osec" id="preguntas"><div class="wrap ofaq"><div><span class="oalabel">{L("Preguntas frecuentes", "Frequently asked questions")}</span><h2>{L("Respuestas cortas<br>a dudas de siempre.", "Short answers<br>to common questions.")}</h2>'
           f'<p class="omuted">{L("¿Bastoncillos? ¿Antibióticos para la otitis? ¿Roncar es peligroso? Cada respuesta enlaza con las fichas completas.", "Cotton buds? Antibiotics for ear infections? Is snoring dangerous? Every answer links to the full articles.")}</p>'
           f'<p class="omore"><a href="{sec_url("preguntas-frecuentes")}">{L("Todas las preguntas →", "All questions →")}</a></p></div><div class="ocard otopics two">{"".join(topic(rw) for rw in faq_rows)}</div></div></section>')

    # ----- preparar la consulta -----
    checks = [("Cuándo empezó el problema y cómo ha cambiado", "When the problem started and how it has changed"), ("Síntomas y situaciones que lo empeoran o alivian", "Symptoms and what worsens or relieves them"),
              ("Medicamentos, alergias y antecedentes relevantes", "Medicines, allergies and relevant medical history"), ("Informes, audiometrías y pruebas anteriores", "Previous reports, hearing tests and other results"),
              ("Preguntas y prioridades para la consulta", "Questions and priorities for the appointment")]
    chk_h = "".join(f'<label class="ocheck"><input type="checkbox"> {E(L(a, b))}</label>' for a, b in checks)
    consulta = (f'<section class="osec" id="pacientes"><div class="wrap ogrid2"><div><span class="oalabel">{L("Preparar la consulta", "Prepare for your appointment")}</span><h2>{L("Mejor información.<br>Mejor conversación.", "Better information.<br>Better conversations.")}</h2>'
                f'<p class="omuted">{L("Una lista práctica para ordenar lo que quieres comentar. No se guarda ni se envía ningún dato.", "A practical checklist to organise what you want to discuss. No information is stored or sent.")}</p>'
                f'<div id="ochecklist">{chk_h}</div><p class="osmall" id="ocheckn" role="status" aria-live="polite">{L("0 de 5 puntos preparados", "0 of 5 items prepared")}</p></div>'
                f'<div class="ocard"><span class="oalabel">{L("Aprender y conectar", "Learn and connect")}</span><h3>{L("Audiología, logopedia y atención primaria", "Audiology, speech therapy and primary care")}</h3>'
                f'<p>{L("La atención ORL incluye coordinación con audiología, logopedia, neurología, alergología, pediatría, neumología y oncología, según el problema clínico y las competencias profesionales de cada país.", "ENT care involves coordination with audiology, speech and language therapy, neurology, allergy, paediatrics, respiratory medicine and oncology, according to clinical needs and local professional roles.")}</p>'
                f'<a class="ores1" href="https://www.enthealth.org/conditions-treatments-a-z/" target="_blank" rel="noopener"><strong>ENT Health · A–Z ↗</strong><span>{L("Información divulgativa de la AAO-HNS (en inglés).", "Patient information from the AAO-HNS.")}</span></a>'
                f'<a class="ores1" href="https://www.nidcd.nih.gov/" target="_blank" rel="noopener"><strong>NIDCD · NIH ↗</strong><span>{L("Audición, equilibrio, voz, lenguaje, gusto y olfato.", "Hearing, balance, voice, speech, taste and smell.")}</span></a>'
                f'<a class="ores1" href="https://medpedia.net/" target="_blank" rel="noopener"><strong>Medpedia ↗</strong><span>{L("El portal general de la red y los exámenes de todas las especialidades.", "The network’s main portal and exams for every specialty.")}</span></a></div></div></section>')
    consulta_js = ("<script>(function(){var B=document.getElementById('ochecklist'),n=document.getElementById('ocheckn');if(!B||!n)return;var ES=" + json.dumps(es) + ";"
                   "function c(){var k=B.querySelectorAll('input:checked').length;n.textContent=ES?(k+' de 5 puntos preparados'):(k+' of 5 items prepared');}B.addEventListener('change',c);c();})();</script>")

    # ----- red de pedias y responsabilidad editorial -----
    net_h = "".join(f'<a href="{u}" target="_blank" rel="noopener">{a}</a>' for a, u in NET)
    red = (f'<section class="osec" id="red"><div class="wrap"><div class="ohead"><div><span class="oalabel">{L("La red de pedias médicas", "The medical encyclopedia network")}</span><h2>{L("Un oído, un cuerpo, una red.", "One ear, one body, one network.")}</h2></div>'
           f'<p>{L("La audición se cruza con la neurología, la pediatría, la oncología, los fármacos y el envejecimiento. La red conecta cada especialidad; Medpedia reúne la formación.", "Hearing meets neurology, paediatrics, oncology, medicines and ageing. The network connects each specialty; Medpedia brings the training together.")}</p></div>'
           f'<div class="onet">{net_h}</div></div></section>')
    P0, P1, P2 = (g["PROJECT"][lang][k][0] for k in range(3))
    editorial = (f'<section class="osec" id="proyecto"><div class="wrap"><aside class="oedit"><div><h2>{L("Una enciclopedia con responsabilidad editorial.", "An encyclopedia with editorial responsibility.")}</h2>'
                 f'<p>{L("Autor identificado, fuentes enlazadas en cada ficha, fecha real de actualización y el estado de la revisión clínica independiente indicado ficha a ficha. Distingue cribado de diagnóstico y lo que hace cada profesional. Independiente de clínicas, centros auditivos y marcas: sin publicidad ni productos patrocinados.", "A named author, linked sources in every article, genuine update dates and the status of independent clinical review shown article by article. It separates screening from diagnosis and explains what each professional does. Independent of clinics, hearing centres and brands: no advertising or sponsored products.")}</p>'
                 f'<p><a href="{P0}/">{L("Quién está detrás →", "About →")}</a> · <a href="{P2}/">{L("Fuentes →", "Sources →")}</a> · <a href="https://medpedia.net/" target="_blank" rel="noopener">Medpedia ↗</a></p></div>'
                 f'<a class="obtn" href="{P1}/">{L("Ver el enfoque editorial", "Read the editorial approach")}</a></aside></div></section>')

    body = ('<div class="och">' + hero + portals + alert + laminas + oido + nariz + garganta + trans + audio + aprender + urg + pru + tra + historia
            + guias + bl + faq + consulta + consulta_js + red + editorial + zoom_dlg + '</div>')
    title = L("Orlpedia · Escuchar. Respirar. Hablar y tragar: otorrinolaringología", "Orlpedia · Hear. Breathe. Speak and swallow: otolaryngology (ENT)")
    desc = L("Escuchar. Respirar. Hablar y tragar. Enciclopedia de otorrinolaringología en español y en inglés: oído y equilibrio, nariz y senos paranasales, garganta, voz y laringe, audiología y rehabilitación, urgencias, pruebas, tratamientos y fármacos, con fuentes científicas actuales.",
             "Hear. Breathe. Speak and swallow. An encyclopedia of otolaryngology (ENT) in English and Spanish: ear and balance, nose and sinuses, throat, voice and larynx, audiology and rehabilitation, emergencies, tests, treatments and medicines, with up-to-date scientific sources.")
    g["write"](path, g["page"](lang, path, title, desc, body, full_title=True))



# ---------- Blog: src/blog/<lang>/AAAA-MM-DD-slug.md (nunca se borran entradas; la más reciente primero) ----------
def blog_posts(lang, g):
    d = g["blog_dir"](lang)
    out = []
    if not os.path.isdir(d):
        return out
    for fn in sorted(os.listdir(d), reverse=True):
        m = re.match(r"(\d{4}-\d{2}-\d{2})-(.+)\.md$", fn)
        if not m:
            continue
        meta, body = g["read_md"](os.path.join(d, fn))
        meta.update(date=m.group(1), slug=m.group(2), body=body)
        if meta.get("date") <= max(g["TODAY"], __import__("datetime").date.today().isoformat()) or os.environ.get("BLOG_FUTURO") == "1":
            out.append(meta)
    return out


def blog(lang, g, search):
    posts = blog_posts(lang, g)
    if not posts:
        return
    es = lang == "es"
    lp = "" if es else "en/"
    t = g["T"][lang]
    cards = []
    for p in posts:
        path = f"{lp}blog/{p['slug']}/"
        r = g["prefix"](path)
        src_ = p["body"] if es else g["en_links"](p["body"], "blog")
        body = g["md"](src_, lang)
        fig = ""
        if p.get("img") and g["has_img"](p["img"]):
            fig = g["figure"](p["img"], p.get("img_alt", p["title"]), p.get("img_pie", ""), lang, "fig hero")
        disc = f'<p class="disclaim">{t["disclaimer"]}</p>' if p.get("health") == "si" else ""
        fd = g["fdate"](p["date"], lang)
        head = (f'<header class="phead wrap"><nav class="crumbs" aria-label="breadcrumb"><a href="{r}{lp}">{"Inicio" if es else "Home"}</a> › <a href="../">Blog</a></nav>'
                f'<span class="eyebrow">Blog · <time datetime="{p["date"]}">{fd}</time></span><h1>{esc(p["title"])}</h1><p class="lead">{esc(p["desc"])}</p>'
                f'<p class="byline"><a href="{r}{lp}{g["PROJECT"][lang][0][0]}/">{esc(t["by"])}</a></p></header>')
        html_ = head + f'<div class="wrap article"><article class="prose">{disc}{fig}{body}</article></div>'
        html_ = html_.replace("@@R@@", r)
        g["write"](path + "index.html", g["page"](lang, path, p["title"], p["desc"], html_, ldtype="BlogPosting", og_type="article",
                   extra_ld={"datePublished": p["date"], "headline": p["title"], "author": {"@type": "Person", "name": "Alejandro Rosàs"}},
                   og_img=p.get("img") if p.get("img") and g["has_img"](p["img"]) else None))
        search.append({"t": p["title"], "d": p["desc"], "u": path[len(lp):], "k": "Blog", "n": g["strip_tags"](html_)[:1200]})
        img = f'<span class="cimg"><img src="../{"../" if not es else ""}assets/img/{p["img"]}.jpg" alt="" width="640" height="360" loading="lazy" decoding="async"></span>' if p.get("img") and g["has_img"](p["img"]) else ""
        cards.append(f'<a class="card post" href="./{p["slug"]}/">{img}<span class="tag"><time datetime="{p["date"]}">{fd}</time></span><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="more">{"Leer →" if es else "Read →"}</span></a>')
    path = f"{lp}blog/"
    title = "Blog de Orlpedia" if es else "Orlpedia blog"
    desc = ("Entradas sobre oído, nariz y garganta: estudios recientes explicados, audición y ruido, vértigo, urgencias que no pueden esperar, mitos frecuentes e historia de la otorrinolaringología. Las entradas anteriores se conservan siempre."
            if es else "Posts on the ear, nose and throat: recent studies explained, hearing and noise, vertigo, emergencies that cannot wait, common myths and the history of otolaryngology. Older posts always stay.")
    body = (f'<header class="phead wrap"><span class="eyebrow">Blog</span><h1>{title}</h1><p class="lead">{desc}</p><p><a href="./feed.xml">RSS</a></p></header>'
            f'<section class="wrap section" style="padding-top:0"><div class="grid">{"".join(cards)}</div></section>')
    g["write"](path + "index.html", g["page"](lang, path, title, desc, body, alt=("en/blog/" if es else "blog/")))
    site = g["SITE"]
    items = "".join(f'<item><title>{esc(p["title"])}</title><link>{site}{lp}blog/{p["slug"]}/</link><guid>{site}{lp}blog/{p["slug"]}/</guid><pubDate>{p["date"]}</pubDate><description>{esc(p["desc"])}</description></item>' for p in posts[:30])
    rss = f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{title}</title><link>{site}{lp}blog/</link><description>{esc(desc)}</description><language>{lang}</language>{items}</channel></rss>'
    os.makedirs(os.path.join(g["OUT"], path), exist_ok=True)
    open(os.path.join(g["OUT"], path, "feed.xml"), "w", encoding="utf-8").write(rss)


