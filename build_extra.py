"""Oralpedia · páginas especiales: portada, páginas del proyecto, buscador, blog y 404."""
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
    body = ('<header class="phead wrap"><span class="eyebrow">' + ("Buscador" if es_ else "Search") + '</span><h1>' + ("Buscar en Oralpedia" if es_ else "Search Oralpedia") + '</h1>'
            '<p class="lead">' + ("Escribe un síntoma, una enfermedad, una prueba, un tratamiento o una sigla (ATM, CBCT, MIH, FDI…). Busca en títulos, apartados y texto de todas las fichas, y tolera faltas de ortografía." if es_ else "Type a symptom, a condition, a test, a treatment or an abbreviation (TMJ, CBCT, MIH, FDI…). It searches titles, headings and text of every article and tolerates typos.") + '</p></header>'
            '<section class="wrap section srch-page"><div id="srch-page"><noscript>' + ("El buscador necesita JavaScript." if es_ else "The search needs JavaScript.") + '</noscript></div></section>')
    g["write"](sp, g["page"](lang, sp, "Buscar" if es_ else "Search", "Buscador de Oralpedia" if es_ else "Search Oralpedia", body, alt=("en/search/index.html" if es_ else "buscar/index.html")))
    home(lang, g, allsec)
    if lang == "es":
        out = ('<header class="phead wrap"><span class="eyebrow">404</span><h1>Página no encontrada</h1>'
               '<p class="lead">La dirección no existe o ha cambiado. Puedes volver a la portada o buscar en todos los temas.</p>'
               '<p><a class="btn primary" href="/">Volver a la portada</a></p></header>')
        h = g["page"]("es", "404.html", "Página no encontrada", "La página que buscas no existe.", out)
        h = h.replace('href="./', 'href="/').replace('src="./', 'src="/')
        g["write"]("404.html", h)


# ---------- Portada (sobre el diseño de Alex: tools/ref/oral-home.html) ----------
# Tipos del mapa de la odontología: (id, nombre ES, nombre EN, secciones ES del catálogo)
KINDS = [("boca", "La boca", "The mouth", ["boca-y-salud"]),
         ("higiene", "Higiene", "Hygiene", ["higiene-bucodental"]),
         ("sintomas", "Síntomas", "Symptoms", ["sintomas"]),
         ("enfermedades", "Enfermedades", "Conditions", ["enfermedades"]),
         ("general", "Salud general", "General health", ["boca-y-salud-general"]),
         ("urgencias", "Urgencias", "Emergencies", ["urgencias"]),
         ("pruebas", "Pruebas", "Tests", ["pruebas"]),
         ("tratamientos", "Tratamientos", "Treatments", ["tratamientos"]),
         ("farmacos", "Fármacos", "Medicines", ["farmacos"]),
         ("saber", "Guías e historia", "Guidelines & history", ["guias", "novedades", "historia", "personajes", "preguntas-frecuentes"])]
# Descripción de cada grupo del catálogo (sección ES, grupo ES) -> (ES, EN)
GROUP_DESC = {
    ("boca-y-salud", "Cómo es la boca"): ("Dientes, encía, hueso, saliva, lengua, mordida y nervios: de la estructura a la función.", "Teeth, gums, bone, saliva, tongue, bite and nerves: from structure to function."),
    ("boca-y-salud", "Salud oral y prevención"): ("Revisiones, azúcares, flúor, tabaco y alcohol, y las desigualdades en salud oral.", "Check-ups, sugars, fluoride, tobacco and alcohol, and inequalities in oral health."),
    ("higiene-bucodental", "Higiene en casa"): ("Cepillado, pasta con flúor, limpieza interdental y cuidados adaptados a cada etapa y a cada boca.", "Brushing, fluoride toothpaste, interdental cleaning and care adapted to each stage and each mouth."),
    ("higiene-bucodental", "Prevención profesional"): ("Limpieza profesional, barniz de flúor, selladores, riesgo de caries y el papel de la higienista dental.", "Professional cleaning, fluoride varnish, sealants, caries risk and the dental hygienist's role."),
    ("sintomas", "Del síntoma al contexto"): ("Qué puede significar cada síntoma, sus signos de alarma y quién debe valorarlo.", "What each symptom may mean, its warning signs and who should assess it."),
    ("enfermedades", "Caries y tejidos duros"): ("Caries, erosión, desgaste, sensibilidad y defectos del esmalte y la dentina.", "Caries, erosion, wear, sensitivity and defects of enamel and dentine."),
    ("enfermedades", "Pulpa y periápice"): ("Pulpitis, necrosis, abscesos y lesiones en la punta de la raíz.", "Pulpitis, necrosis, abscesses and lesions at the root tip."),
    ("enfermedades", "Encías y periodonto"): ("Gingivitis y periodontitis, y su relación con el tabaco, la diabetes y el corazón.", "Gingivitis and periodontitis, and their links with smoking, diabetes and the heart."),
    ("enfermedades", "Mucosa oral"): ("Aftas, herpes, candidiasis, liquen plano, leucoplasia y otras lesiones de la mucosa.", "Ulcers, herpes, candidiasis, lichen planus, leukoplakia and other mucosal lesions."),
    ("enfermedades", "Glándulas salivales"): ("Boca seca, Sjögren, cálculos, infecciones y tumores de las glándulas salivales.", "Dry mouth, Sjögren's, stones, infections and tumours of the salivary glands."),
    ("enfermedades", "Cáncer oral y patología de los maxilares"): ("Lesiones sospechosas, cáncer oral y orofaríngeo, quistes, tumores y osteonecrosis.", "Suspicious lesions, oral and oropharyngeal cancer, cysts, tumours and osteonecrosis."),
    ("enfermedades", "Cirugía oral y maxilofacial"): ("Muelas del juicio, infecciones, fracturas, deformidades, fisuras y frenillos.", "Wisdom teeth, infections, fractures, deformities, clefts and tongue-tie."),
    ("enfermedades", "Implantes y tejidos periimplantarios"): ("Mucositis, periimplantitis, fracasos y complicaciones mecánicas de los implantes.", "Mucositis, peri-implantitis, failures and mechanical complications of implants."),
    ("enfermedades", "Ortodoncia y desarrollo"): ("Maloclusiones, apiñamiento, dientes incluidos, agenesias y hábitos orales.", "Malocclusion, crowding, impacted teeth, missing teeth and oral habits."),
    ("enfermedades", "Odontopediatría"): ("Dientes de leche, caries y golpes en la infancia, necesidades especiales y miedo al dentista.", "Baby teeth, childhood decay and injuries, special needs and fear of the dentist."),
    ("enfermedades", "Prótesis y pérdida dental"): ("Perder dientes, vivir con una dentadura y lo que ocurre con el hueso.", "Losing teeth, living with dentures and what happens to the bone."),
    ("enfermedades", "Articulación temporomandibular y dolor orofacial"): ("ATM, bruxismo, neuralgia del trigémino, boca ardiente y dolor que no viene del diente.", "Jaw joint, bruxism, trigeminal neuralgia, burning mouth and pain that is not from the tooth."),
    ("enfermedades", "Otros problemas"): ("Halitosis, ronquido y apnea, lesiones en el deporte y alergias a materiales.", "Halitosis, snoring and apnoea, sports injuries and allergies to materials."),
    ("boca-y-salud-general", "La boca y el resto del cuerpo"): ("Diabetes, corazón, anticoagulantes, antirresortivos, embarazo, cáncer y otras situaciones que cambian el cuidado dental.", "Diabetes, the heart, anticoagulants, antiresorptives, pregnancy, cancer and other situations that change dental care."),
    ("boca-y-salud-general", "Etapas y situaciones especiales"): ("Personas mayores, discapacidad, ansiedad dental, residencias y lo que ve la atención primaria.", "Older people, disability, dental anxiety, care homes and what primary care sees."),
    ("urgencias", "Urgencias dentales"): ("Qué hacer ante el dolor intenso, la infección, los golpes y la hemorragia, y cuándo ir ya.", "What to do about severe pain, infection, injuries and bleeding, and when to go now."),
    ("pruebas", "Exploración"): ("Historia, odontograma, sondaje periodontal, vitalidad pulpar, caries y oclusión.", "History, dental charting, periodontal probing, pulp testing, caries and occlusion."),
    ("pruebas", "Imagen"): ("Radiografías intraorales, panorámica, TC de haz cónico y resonancia: indicación y dosis.", "Intraoral and panoramic radiographs, cone beam CT and MRI: indications and doses."),
    ("pruebas", "Laboratorio y otras pruebas"): ("Biopsia, citología, saliva, microbiología, escáner intraoral y estudios del sueño.", "Biopsy, cytology, saliva, microbiology, intraoral scanning and sleep studies."),
    ("tratamientos", "Odontología conservadora"): ("Empastes, ionómero, remineralización e infiltración: conservar antes que sustituir.", "Fillings, glass ionomer, remineralisation and infiltration: preserve before replacing."),
    ("tratamientos", "Endodoncia"): ("Tratamiento de conductos, pulpotomía, retratamiento, cirugía apical y endodoncia regenerativa.", "Root canal treatment, pulpotomy, retreatment, apical surgery and regenerative endodontics."),
    ("tratamientos", "Periodoncia"): ("Raspado, tratamiento por etapas, cirugía, injertos y mantenimiento periodontal.", "Scaling, stepwise therapy, surgery, grafts and periodontal maintenance."),
    ("tratamientos", "Cirugía oral e implantes"): ("Extracciones, muelas del juicio, implantes, injertos óseos, elevación de seno y cirugía ortognática.", "Extractions, wisdom teeth, implants, bone grafts, sinus lift and orthognathic surgery."),
    ("tratamientos", "Prótesis"): ("Coronas, puentes, prótesis removibles y completas, sobredentaduras y materiales.", "Crowns, bridges, partial and complete dentures, overdentures and materials."),
    ("tratamientos", "Ortodoncia"): ("Brackets, alineadores, ortodoncia infantil y del adulto, retenedores y ortodoncia sin control presencial.", "Braces, aligners, children's and adult orthodontics, retainers and remote orthodontics."),
    ("tratamientos", "Estética dental"): ("Blanqueamiento, carillas y manchas del esmalte, con expectativas realistas.", "Whitening, veneers and enamel stains, with realistic expectations."),
    ("tratamientos", "Otros procedimientos"): ("Anestesia, sedación, férulas, dispositivos de avance mandibular, protectores, láser y odontología digital.", "Anaesthesia, sedation, splints, mandibular advancement devices, mouthguards, lasers and digital dentistry."),
    ("farmacos", "Fármacos en odontología"): ("Analgésicos, antibióticos, anestésicos, antisépticos, fluoruros y antirresortivos, sin pautas individuales.", "Painkillers, antibiotics, anaesthetics, antiseptics, fluorides and antiresorptives, without individual regimens."),
    ("guias", "Guías y sociedades"): ("Clasificaciones, guías clínicas y documentos de consenso, con su edición vigente.", "Classifications, clinical guidelines and consensus documents, in their current editions."),
    ("novedades", "Avances recientes"): ("Qué hay de nuevo en odontología y qué falta por demostrar.", "What is new in dentistry and what still needs to be proven."),
    ("historia", "Historia de la odontología"): ("Del gusano dental y los sacamuelas a la osteointegración.", "From the tooth worm and tooth-drawers to osseointegration."),
    ("personajes", "Personajes"): ("Las personas que construyeron la odontología.", "The people who built dentistry."),
    ("preguntas-frecuentes", "Dudas"): ("Respuestas cortas a las preguntas más frecuentes.", "Short answers to the most common questions."),
}
# Áreas clínicas y campos de práctica: (ES, EN, destino) — destino «sección|grupo» abre esa área del mapa; «sección/slug» lleva a la ficha
CLINICAL = [
    [("Odontología conservadora", "Restorative dentistry", "enfermedades|Caries y tejidos duros"),
     ("Endodoncia", "Endodontics", "enfermedades|Pulpa y periápice"),
     ("Periodoncia", "Periodontics", "enfermedades|Encías y periodonto"),
     ("Ortodoncia y ortopedia dentofacial", "Orthodontics & dentofacial orthopaedics", "enfermedades|Ortodoncia y desarrollo"),
     ("Cirugía oral y maxilofacial", "Oral & maxillofacial surgery", "enfermedades|Cirugía oral y maxilofacial"),
     ("Implantología", "Implant dentistry", "enfermedades|Implantes y tejidos periimplantarios"),
     ("Prótesis y rehabilitación oral", "Prosthodontics & oral rehabilitation", "tratamientos|Prótesis"),
     ("Odontopediatría", "Paediatric dentistry", "enfermedades|Odontopediatría")],
    [("Medicina oral", "Oral medicine", "enfermedades|Mucosa oral"),
     ("Glándulas salivales", "Salivary glands", "enfermedades|Glándulas salivales"),
     ("Patología y cáncer oral", "Oral pathology & cancer", "enfermedades|Cáncer oral y patología de los maxilares"),
     ("ATM y dolor orofacial", "TMD & orofacial pain", "enfermedades|Articulación temporomandibular y dolor orofacial"),
     ("Estética dental", "Aesthetic dentistry", "tratamientos|Estética dental"),
     ("Radiología oral y maxilofacial", "Oral & maxillofacial radiology", "pruebas|Imagen"),
     ("Odontología del sueño", "Dental sleep medicine", "enfermedades/ronquido-y-apnea-del-sueno-papel-del-dentista"),
     ("Odontología deportiva", "Sports dentistry", "boca-y-salud-general/deportistas-y-salud-oral")],
]
SOURCES = [("OMS", "WHO", "Salud bucodental y salud pública", "Oral health & public health", "https://www.who.int/news-room/fact-sheets/detail/oral-health"),
           ("ADA · 2019", "ADA · 2019", "Antibióticos en el dolor y la inflamación dental", "Antibiotics for dental pain & swelling", "https://www.ada.org/resources/research/science/evidence-based-dental-research/antibiotics-for-dental-pain-and-swelling/"),
           ("EFP", "EFP", "Guías de práctica clínica en periodoncia", "Periodontal clinical practice guidelines", "https://www.efp.org/education/continuing-education/clinical-guidelines/"),
           ("SDCEP", "SDCEP", "Guías para la práctica odontológica", "Dental practice guidance", "https://www.sdcep.org.uk/published-guidance/"),
           ("IADT", "IADT", "Traumatismos dentales", "Dental trauma", "https://www.iadt-dentaltrauma.org/"),
           ("Cochrane Oral Health", "Cochrane Oral Health", "Revisiones sistemáticas", "Systematic reviews", "https://oralhealth.cochrane.org/")]
# Odontograma: edades de erupción orientativas (ADA, Tooth eruption charts; AAPD). Permanentes en años; temporales en meses (erupción) y años (caída).
PERM_NAME = {1: ("incisivo central", "central incisor"), 2: ("incisivo lateral", "lateral incisor"), 3: ("canino", "canine"), 4: ("primer premolar", "first premolar"),
             5: ("segundo premolar", "second premolar"), 6: ("primer molar", "first molar"), 7: ("segundo molar", "second molar"), 8: ("tercer molar", "third molar")}
PRIM_NAME = {1: ("incisivo central", "central incisor"), 2: ("incisivo lateral", "lateral incisor"), 3: ("canino", "canine"), 4: ("primer molar", "first molar"), 5: ("segundo molar", "second molar")}
QUAD = {1: ("superior derecho", "upper right"), 2: ("superior izquierdo", "upper left"), 3: ("inferior izquierdo", "lower left"), 4: ("inferior derecho", "lower right")}
PERM_ERUPT = {"sup": {1: "7–8", 2: "8–9", 3: "11–12", 4: "10–11", 5: "10–12", 6: "6–7", 7: "12–13", 8: "17–21"},
              "inf": {1: "6–7", 2: "7–8", 3: "9–10", 4: "10–12", 5: "11–12", 6: "6–7", 7: "11–13", 8: "17–21"}}
PRIM_ERUPT = {"sup": {1: "8–12", 2: "9–13", 3: "16–22", 4: "13–19", 5: "25–33"}, "inf": {1: "6–10", 2: "10–16", 3: "17–23", 4: "14–18", 5: "23–31"}}
PRIM_SHED = {"sup": {1: "6–7", 2: "7–8", 3: "10–12", 4: "9–11", 5: "10–12"}, "inf": {1: "6–7", 2: "7–8", 3: "9–12", 4: "9–11", 5: "10–12"}}
# Siluetas de los dientes (raíz arriba, corona abajo; los inferiores se invierten con CSS)
TOOTH_SVG = {
    "i": '<path class="r" d="M11 30 L13 4 Q15 1 17 4 L19 30 Z"/><path class="c" d="M8 28 H22 L21 43 Q15 50 9 43 Z"/>',
    "c": '<path class="r" d="M11 30 L13.5 1.5 Q15 -.5 16.5 1.5 L19 30 Z"/><path class="c" d="M8 28 H22 L20.5 41 L15 50 L9.5 41 Z"/>',
    "p": '<path class="r" d="M10 30 L13 5 Q15 2 17 5 L20 30 Z"/><path class="c" d="M6 28 H24 Q25 40 20 47 Q15 50 10 47 Q5 40 6 28 Z"/>',
    "m": '<path class="r" d="M5 30 L7.5 6 Q9 3 10.5 6 L14 28 H16 L19.5 6 Q21 3 22.5 6 L25 30 Z"/><path class="c" d="M3 28 H27 Q28 41 24 47 Q15 51 6 47 Q2 41 3 28 Z"/>',
}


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

    def link(ses, slug):
        """(url relativa desde la portada, sólo en español) o (None, False) si la ficha aún no existe."""
        es_ok = slug in ES_ITEMS.get(ses, set())
        if es:
            return (f"{ses}/{slug}/", False) if es_ok else (None, False)
        en = g["PAIR"].get(f"{ses}/{slug}/")
        if en and en.split("/")[0] in g["avail"]("en"):
            return en, False
        return (f"../{ses}/{slug}/", True) if es_ok else (None, False)

    S_MENU = {a[0]: b[2] for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"][lang])}

    def sec_url(ses):
        """Índice de la sección; si aún no tiene fichas, el buscador con el nombre de la sección (nunca un enlace roto)."""
        if es and ses in g["avail"]("es"):
            return f"{ses}/"
        if not es and S_EN[ses] in g["avail"]("en"):
            return f"{S_EN[ses]}/"
        if not es and ses in g["avail"]("es"):
            return f"../{ses}/"
        from urllib.parse import quote
        return ("buscar/?q=" if es else "search/?q=") + quote(S_MENU[ses])

    def href(ref):
        """Enlace a una ficha del catálogo («sección/slug»); si aún no está publicada, el buscador con su título (nunca un enlace roto)."""
        ses, slug = ref.split("/")
        u, _ = link(ses, slug)
        if u:
            return u
        row = row_of.get((ses, slug))
        if row is None:
            raise KeyError(f"Portada: {ref} no está en CATALOGO.txt")
        from urllib.parse import quote
        return ("buscar/?q=" if es else "search/?q=") + quote(row[5] if es else row[6])

    def title(ref):
        row = row_of[tuple(ref.split("/"))]
        return row[5] if es else row[6]

    def alink(ref, text=None, cls=""):
        u, es_only = (link(*ref.split("/")))
        t = E(text or title(ref))
        c = f' class="{cls}"' if cls else ""
        if u:
            return f'<a{c} href="{u}"' + (' hreflang="es"' if es_only else "") + f'>{t}' + (' <small>(ES)</small>' if es_only else "") + '</a>'
        return f'<a{c} href="{href(ref)}">{t}</a>'

    # ----- cifras calculadas del catálogo -----
    n_all = len(cat)
    n_enf, n_sin, n_hig, n_gen, n_tra = (count(s) for s in ("enfermedades", "sintomas", "higiene-bucodental", "boca-y-salud-general", "tratamientos"))
    groups = []  # (sección, grupo ES, grupo EN, filas) en el orden del catálogo
    for row in cat:
        if not groups or groups[-1][0] != row[0] or groups[-1][1] != row[7]:
            groups.append((row[0], row[7], row[8], []))
        groups[-1][3].append(row)
    gid = {(s, ge): slugify(f"{s}-{ge}") for s, ge, _, _ in groups}

    # ----- héroe -----
    chips = [("Caries", "Caries", "enfermedades/caries-dental"), ("Periodontitis", "Periodontitis", "enfermedades/periodontitis"),
             ("Implantes", "Implants", "tratamientos/implantes-dentales"), ("Bruxismo", "Bruxism", "enfermedades/bruxismo"),
             ("Flúor", "Fluoride", "boca-y-salud/el-fluor-beneficios-y-seguridad"), ("Muelas del juicio", "Wisdom teeth", "enfermedades/muelas-del-juicio-incluidas")]
    chips_h = "".join(f'<a href="{href(ref)}">{E(L(a, b))}</a>' for a, b, ref in chips)
    PARTS = [("Esmalte", "Enamel", "Enamel", "boca-y-salud/esmalte-dentina-y-cemento"),
             ("Dentina", "Dentine", "Dentin", "boca-y-salud/esmalte-dentina-y-cemento"),
             ("Pulpa", "Pulp", "Pulp", "boca-y-salud/la-pulpa-dental"),
             ("Encía", "Gum (gingiva)", "Gums", "boca-y-salud/el-periodonto-encia-ligamento-y-hueso-alveolar"),
             ("Hueso alveolar", "Alveolar bone", "Bone", "boca-y-salud/el-periodonto-encia-ligamento-y-hueso-alveolar"),
             ("Conducto radicular", "Root canal", "Root Canal", "boca-y-salud/la-pulpa-dental"),
             ("Ligamento periodontal", "Periodontal ligament", "", "boca-y-salud/el-periodonto-encia-ligamento-y-hueso-alveolar"),
             ("Cemento", "Cementum", "", "boca-y-salud/esmalte-dentina-y-cemento")]
    legend = "".join(f'<li>{alink(ref, L(a, b))}' + '</li>' for a, b, c, ref in PARTS)
    dimg = "diente-anatomia-es.webp" if es else "diente-anatomia.webp"
    img_alt = L("Ilustración anatómica de un molar en corte dentro del hueso: esmalte, dentina, pulpa con nervios y vasos, conductos radiculares, encía y hueso alveolar.",
                "Anatomical illustration of a molar in cross-section within the bone: enamel, dentine, pulp with nerves and blood vessels, root canals, gums and alveolar bone.")
    credit = (f'<p class="ocredit">{L("Ilustración", "Illustration")}: <a href="https://commons.wikimedia.org/wiki/File:Blausen_0863_ToothAnatomy_02.png" target="_blank" rel="noopener">BruceBlaus / Blausen Medical</a> · '
              f'<a href="https://creativecommons.org/licenses/by/3.0/{"deed.es" if es else ""}" target="_blank" rel="license noopener">CC BY 3.0</a>{L(" · reescalada, convertida a WebP y con rótulos traducidos al español", " · resized and converted to WebP")}</p>')
    fig = (f'<figure class="otooth" aria-labelledby="otooth-t"><div class="otooth-img"><img src="{r}assets/img/{dimg}" width="1200" height="1200" alt="{E(img_alt)}" fetchpriority="high" decoding="async">'
           f'<button type="button" class="ozoombtn" data-zoom="{r}assets/img/{dimg}">{L("Ampliar anatomía", "Enlarge anatomy")}</button></div>'
           f'<div class="otooth-legend"><p class="olegh">{L("Partes del diente", "Parts of the tooth")}</p><ol>{legend}</ol></div>'
           f'<figcaption><span class="eyebrow" id="otooth-t">{L("Dentro del diente", "Inside the tooth")}</span><strong>{L("Una estructura viva. Mucho más que esmalte.", "A living structure. More than enamel.")}</strong>'
           f'<p>{L("El esmalte recubre la corona; la dentina rodea la pulpa, con nervios y vasos. El cemento, el ligamento periodontal y el hueso alveolar sostienen el diente.", "Enamel covers the crown; dentine surrounds the pulp, which contains nerves and blood vessels. Cementum, the periodontal ligament and alveolar bone hold the tooth in place.")}</p>'
           f'<p>{alink("boca-y-salud/anatomia-del-diente", L("Ver la anatomía del diente →", "Explore tooth anatomy →"))}</p>{credit}</figcaption></figure>'
           f'<dialog class="ozoom" id="ozoom-dlg" aria-label="{L("Anatomía del diente ampliada", "Enlarged tooth anatomy")}"><div class="ozoom-bar"><span>{L("Anatomía del diente", "Tooth anatomy")}</span>'
           f'<a href="{r}assets/img/{dimg}" target="_blank" rel="noopener">{L("Abrir en pestaña nueva", "Open in a new tab")}</a><button type="button" data-close>{L("Cerrar ✕", "Close ✕")}</button></div>'
           f'<img src="" width="1200" height="1200" alt="{E(img_alt)}">{credit}</dialog>')
    stats = [(str(len(groups)), L("áreas temáticas en el mapa", "thematic areas on the map")), (str(n_all), L("temas organizados en 14 secciones", "topics in 14 sections")),
             ("ES / EN", L("dos idiomas, una estructura", "two languages, one structure")), (str(len(SOURCES)), L("accesos directos a fuentes originales", "gateways to original sources"))]
    stats_h = "".join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in stats)
    hero = (f'<div class="ohero" id="inicio"><div class="wrap"><div class="ohero-grid"><div><p class="eyebrow">{L("Enciclopedia de odontología", "The dentistry encyclopedia")}</p>'
            f'<h1>{L("Conocer la boca.<br><em>Cuidar la salud.</em>", "Understand the mouth.<br><em>Care for your health.</em>")}</h1>'
            f'<p class="olead">{L("Toda la odontología, conectada: dientes, encías, mucosa oral y función. Enfermedades, diagnóstico, tratamientos, higiene y prevención para pacientes, estudiantes y profesionales, con fuentes científicas citadas.", "Dentistry, connected: teeth, gums, oral mucosa and function. Conditions, diagnosis, treatments, hygiene and prevention for patients, students and professionals, with cited scientific sources.")}</p>'
            f'<form class="search" id="hero-search" role="search"><label class="olabel" for="hero-q">{L("¿Qué quieres comprender?", "What would you like to understand?")}</label>'
            f'<div class="osearch"><input id="hero-q" type="search" placeholder="{L("Caries, periodontitis, implantes, dolor…", "Caries, periodontitis, implants, pain…")}" autocomplete="off"><button type="submit">{L("Buscar", "Search")}</button></div></form>'
            f'<div class="ochips">{chips_h}</div>'
            f'<p class="oactions"><a class="obtn primary" href="#catalogo">{L("Explorar la enciclopedia", "Explore the encyclopedia")}</a><a class="obtn" href="{sec_url("guias")}">{L("Consultar guías", "Browse guidelines")}</a></p>'
            f'<div class="oa11y" role="group" aria-label="{L("Lectura accesible", "Accessible reading")}"><span class="oa11y-t"><b aria-hidden="true">Aa</b> {L("Lectura accesible", "Accessible reading")}</span>'
            f'<button type="button" data-a11y="fs-" aria-label="{L("Reducir el texto", "Smaller text")}">A−</button><span class="a11yv" aria-live="polite">100 %</span><button type="button" data-a11y="fs+" aria-label="{L("Aumentar el texto", "Larger text")}">A+</button>'
            f'<button type="button" data-a11y="hc" aria-pressed="false">{L("Alto contraste", "High contrast")}</button></div>'
            f'<p class="onote">{L("Información para comprender y decidir con tu profesional. No diagnostica ni sustituye una exploración dental.", "Information to support understanding and shared decisions. It does not diagnose and does not replace a dental examination.")}</p></div>'
            f'{fig}</div></div></div>')

    # ----- aviso: hay situaciones que no pueden esperar -----
    band = (f'<div class="oband" id="urgente"><div class="wrap"><b>{L("Hay situaciones que no pueden esperar.", "Some situations cannot wait.")}</b><div>'
            f'<p>{L("Hinchazón de la cara, la boca o el cuello que se extiende, dificultad para tragar o para respirar, fiebre con dolor dental o hinchazón, o una hemorragia que no cede al apretar con una gasa: atención de urgencias inmediata, en España llamando al 112. Un diente permanente arrancado de un golpe se reimplanta mejor en los primeros minutos: cógelo por la corona y busca atención dental ya. Un absceso o un traumatismo dental requieren valoración dental urgente. Esta web no hace triaje.", "Swelling of the face, mouth or neck that is spreading, difficulty swallowing or breathing, a fever with toothache or swelling, or bleeding that does not stop with firm pressure on a gauze pad: seek emergency care immediately (112 in Spain and Europe, 999 in the UK, 911 in the US). A knocked-out adult tooth does best if replanted within minutes: hold it by the crown and get dental care now. A dental abscess or injury needs urgent dental assessment. This site does not triage.")}</p>'
            f'{alink("urgencias/infeccion-dental-con-dificultad-para-tragar-o-respirar", L("Infección con dificultad para tragar o respirar", "Infection with difficulty swallowing or breathing"))} · '
            f'{alink("urgencias/diente-arrancado-de-un-golpe", L("Diente arrancado de un golpe", "Knocked-out tooth"))} · '
            f'{alink("urgencias/flemon-e-hinchazon-facial", L("Flemón e hinchazón de la cara", "Gumboil and facial swelling"))} · '
            f'<a href="https://www.nhs.uk/conditions/dental-abscess/" target="_blank" rel="noopener">{L("Orientación sobre abscesos · NHS ↗", "Dental abscess advice · NHS ↗")}</a></div></div></div>')

    # ----- áreas clínicas y campos de práctica -----
    def clin(item):
        a, b, dest = item
        if "|" in dest:
            ses, ge = dest.split("|")
            return f'<a href="#catalogo" data-area="{gid[(ses, ge)]}">{E(L(a, b))}</a>'
        return f'<a href="{href(dest)}">{E(L(a, b))}</a>'
    clinical = (f'<section class="osec" id="areas-clinicas"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Áreas clínicas y campos de práctica", "Clinical areas & fields of practice")}</p>'
                f'<h2>{L("Toda la odontología, con cada área visible.", "Dentistry, with every field in view.")}</h2></div>'
                f'<p>{L("Áreas de conocimiento y práctica, no una lista de especialidades oficiales: el reconocimiento, la formación y las competencias varían según el país. La cirugía oral y la cirugía maxilofacial se relacionan, pero no son lo mismo.", "Fields of knowledge and practice, not a list of officially recognised specialties: recognition, training and scope vary by country. Oral surgery and maxillofacial surgery are related but are not the same.")}</p></div>'
                f'<h3 class="oarea">{L("Áreas clínicas principales", "Main clinical areas")}</h3><div class="oclin">{"".join(clin(x) for x in CLINICAL[0])}</div>'
                f'<h3 class="oarea">{L("Otras áreas y aplicaciones", "Other fields & applications")}</h3><div class="oclin">{"".join(clin(x) for x in CLINICAL[1])}</div></div></section>')

    # ----- del síntoma al contexto -----
    ROUTES = [("Dolor de muelas", "Toothache", "sintomas/dolor-de-muelas"), ("Encías que sangran", "Bleeding gums", "sintomas/encias-que-sangran"),
              ("Llagas o manchas que no se curan", "Ulcers or patches that do not heal", "sintomas/manchas-blancas-o-rojas-en-la-boca"), ("Diente roto o golpeado", "Broken or injured tooth", "urgencias/diente-roto-por-un-golpe"),
              ("Boca seca", "Dry mouth", "sintomas/boca-seca"), ("Dolor al masticar", "Pain when chewing", "sintomas/dolor-al-masticar")]
    routes_h = "".join(f'<a href="{href(ref)}"><span>{i:02d}</span><strong>{E(L(a, b))} →</strong></a>' for i, (a, b, ref) in enumerate(ROUTES, 1))
    sintomas = (f'<section class="osec" id="orientacion"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Del síntoma al contexto", "From symptoms to context")}</p><h2>{L("Empieza por lo que te preocupa.", "Start with what concerns you.")}</h2></div>'
                f'<p>{L("Accesos para orientar la lectura. No clasifican la gravedad ni diagnostican una causa: cada ficha explica los signos de alarma y quién debe valorarlo.", "Ways into the encyclopedia. They do not grade severity or diagnose a cause: each article explains warning signs and who should assess it.")}</p></div>'
                f'<div class="oroutes">{routes_h}</div><p class="omore"><a href="{sec_url("sintomas")}">{L(f"Los {n_sin} síntomas →", f"All {n_sin} symptoms →")}</a></p></div></section>')

    # ----- higiene bucodental: sección propia -----
    HIG = [("Higiene en casa", ["higiene-bucodental/cepillado-dental-tecnica-y-frecuencia", "higiene-bucodental/dentifricos-cuanto-fluor-y-cual-elegir", "higiene-bucodental/limpieza-interdental-hilo-cepillos-y-otros", "higiene-bucodental/higiene-oral-en-bebes-y-ninos-pequenos"]),
           ("Prevención profesional", ["higiene-bucodental/limpieza-profesional-y-tartrectomia", "higiene-bucodental/barniz-de-fluor-y-otros-fluoruros-profesionales", "higiene-bucodental/selladores-de-fosas-y-fisuras", "higiene-bucodental/valoracion-del-riesgo-de-caries"])]
    en_grp = {row[7]: row[8] for row in cat}
    hig_url = sec_url("higiene-bucodental")
    hig_h = "".join(f'<article><h3>{E(L(gname, en_grp.get(gname, gname)))}</h3><p>{E(L(*GROUP_DESC[("higiene-bucodental", gname)]))}</p><ul>' + "".join(f'<li>{alink(ref)}</li>' for ref in refs) + '</ul></article>' for gname, refs in HIG)
    who = [(L("Dentista u odontólogo", "Dentist"), L("Diagnostica y trata los dientes, las encías y la boca: empastes, endodoncias, extracciones, prótesis, implantes.", "Diagnoses and treats teeth, gums and the mouth: fillings, root canals, extractions, dentures, implants.")),
           (L("Higienista dental", "Dental hygienist"), L("Prevención y educación: limpiezas, sellados y flúor, con la supervisión que marque cada país.", "Prevention and education: cleaning, sealants and fluoride, under the supervision each country requires.")),
           (L("Protésico dental", "Dental technician"), L("Fabrica las prótesis, coronas y férulas que indica el dentista.", "Makes the dentures, crowns and splints the dentist prescribes.")),
           (L("Cirujano oral y maxilofacial", "Oral and maxillofacial surgeon"), L("Médico especialista: tumores, traumatismos graves, infecciones extensas y deformidades de los maxilares y la cara.", "A medical specialist: tumours, major injuries, spreading infections and deformities of the jaws and face.")),
           (L("Médico y enfermera de familia", "GP and practice nurse"), L("Detectan lesiones e infecciones, revisan fármacos y factores de riesgo y derivan.", "Spot lesions and infections, review medicines and risk factors, and refer."))]
    who_h = "".join(f'<div><b>{E(a)}</b>{E(b)}</div>' for a, b in who)
    higiene = (f'<section class="osec ohyg" id="higiene"><div class="wrap ohyg-layout"><div><p class="eyebrow">{L("Sección propia · Higiene bucodental", "A section of its own · Oral hygiene")}</p>'
               f'<h2>{L("Cuidar la boca<br>cada día.", "Caring for your mouth<br>every day.")}</h2>'
               f'<p class="olead">{L(f"{n_hig} fichas sobre lo que de verdad previene la caries y la enfermedad de las encías: el cepillado con pasta fluorada, la limpieza entre los dientes y la prevención profesional, adaptadas a cada etapa de la vida.", f"{n_hig} articles on what really prevents decay and gum disease: brushing with fluoride toothpaste, cleaning between the teeth and professional prevention, adapted to every stage of life.")}</p>'
               f'<p><a class="obtn primary" href="{hig_url}">{L("Ir a Higiene bucodental", "Go to Oral hygiene")}</a> <a class="obtn" href="{href("boca-y-salud/odontologia-higiene-dental-y-atencion-primaria-quien-hace-que")}">{L("Quién hace qué", "Who does what")}</a></p></div>'
               f'<div><div class="ohyg-grid">{hig_h}</div><div class="owho">{who_h}</div></div></div></section>')

    # ----- mapa de la odontología -----
    kind_of = {s: k for k, _, _, secs in KINDS for s in secs}
    total = 0
    card_h = []
    for ses, ge, gen, rows in groups:
        tl = []
        for row in rows:
            u, es_only = link(row[0], row[3])
            t = row[5] if es else row[6]
            if u:
                tl.append(f'<a href="{u}"' + (' hreflang="es"' if es_only else "") + f'>{E(t)}' + (' <small>(ES)</small>' if es_only else "") + '</a>')
            else:
                tl.append(f'<span>{E(t)}</span>')
            total += 1
        sec_name = S_MENU[ses]
        d = GROUP_DESC.get((ses, ge), ("", ""))
        card_h.append(f'<article class="ocard" data-k="{kind_of[ses]}" data-id="{gid[(ses, ge)]}"><div class="ocardtop"><span class="otag">{E(sec_name)}</span><span class="ocnt">{len(rows)}</span></div>'
                      f'<h3>{E(L(ge, gen))}</h3><p>{E(L(*d))}</p><div class="otopics">{"".join(tl)}</div></article>')
    scopes = [("all", L("Todo", "All"))] + [(k, L(a, b)) for k, a, b, _ in KINDS]
    scope_h = "".join(f'<button type="button" data-scope="{k}" aria-pressed="{"true" if k == "all" else "false"}">{E(v)}</button>' for k, v in scopes)
    opts = f'<option value="">{L("Todas las áreas", "All areas")}</option>' + "".join(f'<option value="{gid[(s, ge)]}" data-k="{kind_of[s]}">{E(L(ge, gen))}</option>' for s, ge, gen, _ in groups)
    secl = " · ".join(f'<a href="{sec_url(s[0])}">{E(t[1])}</a>' for s, t in zip(g["SECTIONS"]["es"], g["SECTIONS"][lang]))
    mapa = (f'<section class="osec omap" id="catalogo"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("El mapa de la odontología", "The map of dentistry")}</p><h2>{L("Una especialidad. Todas sus conexiones.", "One discipline. All its connections.")}</h2></div>'
            f'<p>{L(f"{n_all} temas en {len(groups)} áreas: {n_enf} enfermedades, {n_sin} síntomas, {n_hig} de higiene bucodental, {n_gen} sobre la boca y la salud general y {n_tra} tratamientos, además de pruebas, fármacos, guías e historia. Filtra por tipo o por área, o busca un tema: cada uno enlaza con su ficha completa, con fuentes y fecha de actualización.", f"{n_all} topics in {len(groups)} areas: {n_enf} conditions, {n_sin} symptoms, {n_hig} on oral hygiene, {n_gen} on the mouth and general health and {n_tra} treatments, plus tests, medicines, guidelines and history. Filter by type or area, or search for a topic: each one links to its full article, with sources and an update date.")}</p></div>'
            f'<div class="oscope" role="group" aria-label="{L("Tipo de contenido", "Content type")}">{scope_h}</div>'
            f'<div class="ofilter"><input type="search" id="oc-q" aria-label="{L("Filtrar temas", "Filter topics")}" placeholder="{L(f"Filtrar entre {total} temas…", f"Filter {total} topics…")}"><select id="oc-area" aria-label="{L("Área", "Area")}">{opts}</select><button type="button" class="obtn" id="oc-reset">{L("Restablecer", "Reset")}</button></div>'
            f'<p class="ocount" id="oc-n" role="status" aria-live="polite"></p><div class="ogrid" id="oc-cards">{"".join(card_h)}</div>'
            f'<p class="oalt" id="oc-alt" hidden></p><p class="ocount" id="oc-none" hidden>{L("No hay coincidencias. Prueba otro término o restablece los filtros.", "No matches. Try another term or reset the filters.")}</p>'
            f'<div class="oall"><button type="button" class="obtn" id="oc-more" hidden>{L("Ver todas las áreas", "Show all areas")}</button></div>'
            f'<p class="onote">{L("Todas las secciones: ", "All sections: ")}{secl}</p></div></section>')
    mapa_js = ("<script>(function(){var C=document.getElementById('oc-cards');if(!C)return;var cards=[].slice.call(C.children),scope='all',exp=false,"
               "q=document.getElementById('oc-q'),ar=document.getElementById('oc-area'),n=document.getElementById('oc-n'),more=document.getElementById('oc-more'),none=document.getElementById('oc-none'),"
               "sb=[].slice.call(document.querySelectorAll('.och .oscope button')),ES=" + json.dumps(es) + ";"
               "function nm(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();}"
               "cards.forEach(function(c){c._t=[].slice.call(c.querySelectorAll('.otopics>*'));c._h=nm(c.querySelector('h3').textContent);});"
               "function opts(){[].slice.call(ar.options).forEach(function(o){o.hidden=!!(o.value&&scope!=='all'&&o.dataset.k!==scope);});if(ar.selectedOptions[0]&&ar.selectedOptions[0].hidden)ar.value='';}"
               "cards.forEach(function(c){var b=document.createElement('button');b.type='button';b.className='omoret';b.hidden=true;b.addEventListener('click',function(){c._x=true;run();});c.appendChild(b);c._b=b;});"
               "var alt=document.getElementById('oc-alt');"
               "function run(){var s=nm(q.value.trim()),a=ar.value,nt=0,ng=0,shown=0,hits=[];cards.forEach(function(c){var ok=(scope==='all'||c.dataset.k===scope)&&(!a||c.dataset.id===a),v=0,lim=!s&&!a&&!exp&&!c._x;"
               "c._t.forEach(function(t){var m=ok&&(!s||nm(t.textContent).indexOf(s)>=0);t.hidden=!m||(lim&&v>=6);if(m)v++;});"
               "c._b.hidden=!(lim&&v>6);c._b.textContent=ES?('Ver los '+v+' temas'):('Show all '+v+' topics');"
               "if(ok&&s&&v===0&&c._h.indexOf(s)>=0)hits.push(c);ok=ok&&v>0;if(ok){ng++;nt+=v;}"
               "c.hidden=!ok||(!exp&&!s&&!a&&scope==='all'&&shown>=6);if(ok&&!c.hidden)shown++;});"
               "alt.innerHTML='';alt.hidden=!hits.length;if(hits.length){alt.appendChild(document.createTextNode(ES?'Áreas cuyo nombre coincide: ':'Areas whose name matches: '));hits.forEach(function(c){var b=document.createElement('button');b.type='button';b.className='obtn';"
               "b.textContent=c.querySelector('h3').textContent;b.addEventListener('click',function(){q.value='';ar.value=c.dataset.id;exp=true;run();});alt.appendChild(b);});}"
               "more.hidden=exp||!!s||!!a||scope!=='all'||ng<=6;none.hidden=ng>0||hits.length>0;n.textContent=ES?(nt+(nt===1?' tema':' temas')+' en '+ng+(ng===1?' área':' áreas')):(nt+(nt===1?' topic':' topics')+' in '+ng+(ng===1?' area':' areas'));}"
               "sb.forEach(function(b){b.addEventListener('click',function(){scope=b.dataset.scope;sb.forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});opts();run();});});"
               "q.addEventListener('input',run);ar.addEventListener('change',function(){exp=true;run();});more.addEventListener('click',function(){exp=true;run();});"
               "document.getElementById('oc-reset').addEventListener('click',function(){scope='all';exp=false;cards.forEach(function(c){c._x=false;});q.value='';ar.value='';sb.forEach(function(x){x.setAttribute('aria-pressed',String(x.dataset.scope==='all'));});opts();run();});"
               "[].slice.call(document.querySelectorAll('.och [data-area]')).forEach(function(l){l.addEventListener('click',function(e){e.preventDefault();scope='all';q.value='';ar.value=l.dataset.area;exp=true;"
               "sb.forEach(function(x){x.setAttribute('aria-pressed',String(x.dataset.scope==='all'));});opts();run();document.getElementById('catalogo').scrollIntoView();ar.focus({preventScroll:true});});});"
               "run();})();</script>")

    # ----- odontograma FDI -----
    def tooth_links(code, prim):
        q, p = divmod(code, 10)
        refs = []
        if prim:
            refs += ["enfermedades/caries-en-dientes-temporales-tratamiento", "tratamientos/recubrimiento-pulpar-y-pulpotomia", "enfermedades/la-denticion-temporal-y-sus-problemas", "urgencias/golpes-en-los-dientes-de-leche"]
        else:
            refs += ["enfermedades/caries-dental", "tratamientos/endodoncia-o-tratamiento-de-conductos"]
            if p == 8:
                refs += ["enfermedades/muelas-del-juicio-incluidas", "tratamientos/extraccion-de-las-muelas-del-juicio", "enfermedades/pericoronaritis"]
            if p == 3 and q in (1, 2):
                refs += ["enfermedades/caninos-incluidos-y-dientes-retenidos"]
            if p == 6:
                refs += ["higiene-bucodental/selladores-de-fosas-y-fisuras", "enfermedades/hipomineralizacion-incisivo-molar"]
            if p in (1, 2) and q in (1, 2):
                refs += ["urgencias/diente-arrancado-de-un-golpe"]
        refs += ["boca-y-salud/calendario-de-erupcion-dental", "boca-y-salud/la-numeracion-dental-fdi-y-el-odontograma"]
        return [[href(x), title(x)] for x in refs]

    def tooth_data(code, prim):
        q, p = divmod(code, 10)
        qq = q - 4 if prim else q
        arch = "sup" if qq in (1, 2) else "inf"
        n_es, n_en = (PRIM_NAME if prim else PERM_NAME)[p]
        pos_es, pos_en = QUAD[qq]
        if prim:
            name_es, name_en = f"{n_es} temporal {pos_es}", f"{pos_en} primary {n_en}"
            er = (f"Erupción aproximada: {PRIM_ERUPT[arch][p]} meses · se cae hacia los {PRIM_SHED[arch][p]} años", f"Approximate eruption: {PRIM_ERUPT[arch][p]} months · shed at about {PRIM_SHED[arch][p]} years")
        else:
            name_es, name_en = f"{n_es} {pos_es}" + (" (muela del juicio)" if p == 8 else ""), f"{pos_en} {n_en}" + (" (wisdom tooth)" if p == 8 else "")
            er = (f"Erupción aproximada: {PERM_ERUPT[arch][p]} años", f"Approximate eruption: {PERM_ERUPT[arch][p]} years")
        return {"n": str(code), "a": name_es if es else name_en, "b": name_en if es else name_es, "e": er[0] if es else er[1], "l": tooth_links(code, prim)}

    def shape(p, prim):
        if p in (1, 2):
            return "i"
        if p == 3:
            return "c"
        if p in (4, 5) and not prim:
            return "p"
        return "m"

    def tbtn(code, prim):
        q, p = divmod(code, 10)
        d = tooth_data(code, prim)
        low = (q - 4 if prim else q) in (3, 4)
        return (f'<button type="button" class="otb{" low" if low else ""}{" wide" if shape(p, prim) == "m" else ""}" data-t="{code}" aria-pressed="false" aria-label="{E(d["n"] + " · " + d["a"])}">'
                f'<span class="otn">{code}</span><svg viewBox="0 0 30 52" aria-hidden="true" focusable="false">{TOOTH_SVG[shape(p, prim)]}</svg></button>')

    def arch_rows(prim):
        if prim:
            up = ([50 + i for i in range(5, 0, -1)], [60 + i for i in range(1, 6)])
            lo = ([80 + i for i in range(5, 0, -1)], [70 + i for i in range(1, 6)])
        else:
            up = ([10 + i for i in range(8, 0, -1)], [20 + i for i in range(1, 9)])
            lo = ([40 + i for i in range(8, 0, -1)], [30 + i for i in range(1, 9)])
        qn = [L("Derecha del paciente", "Patient's right"), L("Izquierda del paciente", "Patient's left")]

        def row(halves, lab):
            return (f'<div class="oarch" role="group" aria-label="{E(lab)}">' + "".join(
                f'<div class="oquad" role="group" aria-label="{E(qn[k])}">' + "".join(tbtn(c, prim) for c in half) + '</div>' for k, half in enumerate(halves)) + '</div>')
        return row(up, L("Arcada superior", "Upper arch")) + '<div class="omid" aria-hidden="true"></div>' + row(lo, L("Arcada inferior", "Lower arch"))
    teeth = {}
    for prim in (False, True):
        codes = ([q * 10 + p for q in (5, 6, 7, 8) for p in range(1, 6)] if prim else [q * 10 + p for q in (1, 2, 3, 4) for p in range(1, 9)])
        for c in codes:
            teeth[str(c)] = tooth_data(c, prim)
    odg_tx = {"rel": L("Fichas relacionadas", "Related articles"), "other": L("En inglés: ", "In Spanish: ")}
    odonto = (f'<section class="osec oodg" id="odontograma"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Odontograma interactivo · numeración FDI", "Interactive dental chart · FDI numbering")}</p>'
              f'<h2>{L("Cada diente tiene su número.", "Every tooth has a number.")}</h2></div>'
              f'<p>{L("La numeración FDI (ISO 3950) usa dos cifras: la primera indica el cuadrante (1 a 4 en los dientes permanentes, 5 a 8 en los temporales) y la segunda, la posición desde la línea media. El esquema se ve como si miraras de frente a la persona: su lado derecho queda a tu izquierda. Pulsa un diente o recórrelo con el teclado.", "FDI numbering (ISO 3950) uses two digits: the first gives the quadrant (1 to 4 for permanent teeth, 5 to 8 for primary teeth) and the second the position counting from the midline. The chart is drawn as if you were facing the person: their right side is on your left. Select a tooth or move through it with the keyboard.")}</p></div>'
              f'<div class="odg-tog" role="group" aria-label="{L("Dentición", "Dentition")}"><button type="button" data-set="p" aria-pressed="true">{L("Permanentes (32)", "Permanent (32)")}</button><button type="button" data-set="t" aria-pressed="false">{L("Temporales o de leche (20)", "Primary or baby teeth (20)")}</button></div>'
              f'<div class="odg-wrap"><div class="odg" data-set="p">{arch_rows(False)}</div><div class="odg" data-set="t" hidden>{arch_rows(True)}</div></div>'
              f'<div class="odg-info" id="odg-info" role="status" aria-live="polite"><p class="odg-hint">{L("Selecciona un diente para ver su nombre, su edad de erupción aproximada y las fichas relacionadas.", "Select a tooth to see its name, approximate eruption age and related articles.")}</p></div>'
              f'<p class="onote">{L("Edades de erupción orientativas, según las tablas de la American Dental Association y la American Academy of Pediatric Dentistry: varían mucho de un niño a otro y un adelanto o un retraso de meses suele ser normal.", "Eruption ages are approximate, based on the American Dental Association and American Academy of Pediatric Dentistry charts: they vary widely between children, and being months early or late is usually normal.")} '
              f'{alink("boca-y-salud/calendario-de-erupcion-dental", L("Calendario de erupción dental →", "Tooth eruption chart →"))} · {alink("boca-y-salud/la-numeracion-dental-fdi-y-el-odontograma", L("La numeración FDI y el odontograma →", "FDI numbering and the dental chart →"))}</p></div></section>')
    odonto_js = ("<script>(function(){var S=document.getElementById('odontograma');if(!S)return;var D=" + json.dumps(teeth, ensure_ascii=False) + ",T=" + json.dumps(odg_tx, ensure_ascii=False) + ",info=document.getElementById('odg-info');"
                 "function e(s){return String(s).replace(/[&<>\"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;'}[c];});}"
                 "function show(b){var d=D[b.dataset.t];[].slice.call(S.querySelectorAll('.otb')).forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});"
                 "info.innerHTML='<p class=\"odg-name\"><b>'+e(d.n)+'</b> · '+e(d.a)+' <small>/ '+e(d.b)+'</small></p><p class=\"odg-age\">'+e(d.e)+'</p><p class=\"odg-relh\">'+e(T.rel)+'</p><ul>'+d.l.map(function(l){return '<li><a href=\"'+e(l[0])+'\">'+e(l[1])+'</a></li>';}).join('')+'</ul>';}"
                 "S.addEventListener('click',function(ev){var b=ev.target.closest('.otb');if(b)show(b);var t=ev.target.closest('[data-set]');if(t&&t.tagName==='BUTTON'){[].slice.call(S.querySelectorAll('.odg-tog button')).forEach(function(x){x.setAttribute('aria-pressed',String(x===t));});"
                 "[].slice.call(S.querySelectorAll('.odg')).forEach(function(o){o.hidden=o.dataset.set!==t.dataset.set;});}});"
                 "S.addEventListener('keydown',function(ev){var b=ev.target.closest&&ev.target.closest('.otb');if(!b||['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','Home','End'].indexOf(ev.key)<0)return;"
                 "var all=[].slice.call(b.closest('.odg').querySelectorAll('.otb')),i=all.indexOf(b),half=all.length/2,j=i;"
                 "if(ev.key==='ArrowRight')j=Math.min(all.length-1,i+1);else if(ev.key==='ArrowLeft')j=Math.max(0,i-1);else if(ev.key==='ArrowDown')j=i<half?i+half:i;else if(ev.key==='ArrowUp')j=i>=half?i-half:i;else if(ev.key==='Home')j=0;else j=all.length-1;"
                 "ev.preventDefault();all[j].focus();});})();</script>")

    # ----- la boca y la salud general: sección propia -----
    GEN = ["boca-y-salud-general/diabetes-y-salud-oral", "boca-y-salud-general/corazon-endocarditis-y-profilaxis-antibiotica", "boca-y-salud-general/anticoagulantes-antiagregantes-y-tratamiento-dental",
           "boca-y-salud-general/bifosfonatos-denosumab-y-odontologia", "boca-y-salud-general/cancer-quimioterapia-y-radioterapia-cuidar-la-boca", "boca-y-salud-general/farmacos-que-afectan-a-la-boca",
           "boca-y-salud-general/salud-oral-y-neumonia-en-personas-mayores", "boca-y-salud-general/la-boca-en-atencion-primaria-que-ve-el-medico-y-la-enfermera-de-familia"]
    gen_h = "".join(f'<li>{alink(ref)}</li>' for ref in GEN)
    general = (f'<section class="osec odark" id="salud-general"><div class="wrap ogen"><div><p class="eyebrow">{L("Sección propia · La boca y la salud general", "A section of its own · The mouth and general health")}</p>'
               f'<h2>{L("La boca no está aislada.", "The mouth is not isolated.")}</h2>'
               f'<p>{L(f"{n_gen} fichas sobre lo que une la boca con el resto del cuerpo: enfermedades que se notan primero en la boca, fármacos que cambian el tratamiento dental y situaciones —el embarazo, el cáncer, la edad avanzada, la discapacidad— que piden un cuidado adaptado y coordinado con el médico de familia.", f"{n_gen} articles on what links the mouth with the rest of the body: diseases that show first in the mouth, medicines that change dental treatment and situations —pregnancy, cancer, old age, disability— that call for adapted care coordinated with the GP.")}</p>'
               f'<p class="oactions"><a class="obtn" href="{sec_url("boca-y-salud-general")}">{L("Ir a La boca y la salud general", "Go to The mouth and general health")}</a></p></div>'
               f'<ul class="ogenl">{gen_h}</ul></div></section>')

    # ----- la boca en cada etapa -----
    LIFE = [("Infancia y adolescencia", "Children & teenagers", "Erupción, caries temprana, traumatismos y crecimiento.", "Eruption, early caries, injuries and growth.",
             ["higiene-bucodental/higiene-oral-en-bebes-y-ninos-pequenos", "enfermedades/caries-de-la-primera-infancia", "preguntas-frecuentes/cuando-llevar-al-nino-al-dentista-por-primera-vez"]),
            ("Embarazo y salud general", "Pregnancy & general health", "Prevención, encías, enfermedades crónicas y coordinación asistencial.", "Prevention, gums, long-term conditions and coordinated care.",
             ["boca-y-salud-general/salud-oral-en-el-embarazo", "enfermedades/gingivitis-del-embarazo-y-epulis", "preguntas-frecuentes/puedo-ir-al-dentista-embarazada"]),
            ("Envejecimiento y dependencia", "Ageing & dependency", "Sequedad de boca, prótesis, fragilidad y cuidados adaptados.", "Dry mouth, dentures, frailty and adapted care.",
             ["boca-y-salud-general/odontogeriatria-la-boca-en-las-personas-mayores", "higiene-bucodental/higiene-oral-en-personas-dependientes", "higiene-bucodental/cuidado-y-limpieza-de-las-protesis-removibles"])]
    life_h = "".join(f'<article class="olife"><h3>{E(L(a, b))}</h3><p>{E(L(c, d))}</p><ul>' + "".join(f'<li>{alink(x)}</li>' for x in refs) + '</ul></article>' for a, b, c, d, refs in LIFE)
    etapas = (f'<section class="osec" id="etapas"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("La boca en cada etapa", "Oral health through life")}</p><h2>{L("La misma salud. Necesidades distintas.", "The same health. Different needs.")}</h2></div>'
              f'<p>{L("Lo que necesita la boca cambia con la edad: la frecuencia de las revisiones depende del riesgo de cada persona, no de un calendario fijo.", "What the mouth needs changes with age: how often you need a check-up depends on your own risk, not on a fixed calendar.")}</p></div>'
              f'<div class="olifegrid">{life_h}</div><p class="omore">{alink("boca-y-salud/revisiones-dentales-a-lo-largo-de-la-vida", L("Revisiones dentales a lo largo de la vida →", "Dental check-ups throughout life →"))}</p></div></section>')

    # ----- decisiones con contexto -----
    EVID = [("Conservar antes de sustituir", "Preserve before replacing", "Prevención, control de la enfermedad y preservación de los tejidos: un diente propio bien tratado suele ser la mejor opción.", "Prevention, disease control and tissue preservation: a well-treated natural tooth is usually the best option.", "tratamientos/odontologia-minimamente-invasiva"),
            ("Beneficios, riesgos y mantenimiento", "Benefits, harms & upkeep", "Resultados esperables, incertidumbre, efectos adversos, coste y mantenimiento de cada alternativa.", "Expected outcomes, uncertainty, adverse effects, cost and upkeep of each alternative.", "preguntas-frecuentes/implante-puente-o-dentadura"),
            ("Antibióticos con criterio", "Antibiotic stewardship", "Muchos cuadros pulpares y periapicales necesitan tratamiento dental, no antibióticos rutinarios. El dolor dental por sí solo no los justifica.", "Many pulpal and periapical conditions need dental treatment rather than routine antibiotics. Toothache alone does not justify them.", "farmacos/antibioticos-en-odontologia-cuando-si-y-cuando-no")]
    evid_h = "".join(f'<article><h3><a href="{href(ref)}">{E(L(a, b))} →</a></h3><p>{E(L(c, d))}</p></article>' for a, b, c, d, ref in EVID)
    decisiones = (f'<section class="osec" id="decisiones"><div class="wrap"><div class="oevid"><div><p class="eyebrow">{L("Decisiones con contexto", "Decisions in context")}</p><h2>{L("Tratar no es solo elegir una técnica.", "Treatment is more than a technique.")}</h2>'
                  f'<p>{L("Un buen tratamiento empieza por un diagnóstico y compara conservación, intervención, seguimiento y alternativas. Las preferencias de la persona también cuentan. Aquí no hay pautas ni dosis individuales.", "Good treatment starts with a diagnosis and compares preservation, intervention, monitoring and alternatives. Personal preferences matter too. There are no individual regimens or doses here.")}</p>'
                  f'<p class="oactions"><a class="obtn" href="{sec_url("tratamientos")}">{L("Tratamientos", "Treatments")}</a><a class="obtn" href="{sec_url("farmacos")}">{L("Fármacos", "Medicines")}</a>'
                  f'<a class="opill" href="https://www.ada.org/resources/research/science/evidence-based-dental-research/antibiotics-for-dental-pain-and-swelling/" target="_blank" rel="noopener">ADA · antibiotic stewardship ↗</a></p></div>'
                  f'<div class="oevidc">{evid_h}</div></div></div></section>')

    # ----- Medpedia: banda azul a todo el ancho -----
    ex_ok = ("examenes" if es else "exams") in g["avail"](lang)
    free = f'<a class="obtn mpfree" href="{"examenes/" if es else "exams/"}">{L("Probar 5 preguntas gratis", "Try 5 free questions")}</a>' if ex_ok else ""
    mp_p = (L("Prueba gratis 5 preguntas aquí. ", "Try 5 free questions here. ") if ex_ok else "") + L(
        "En Medpedia tienes 5 exámenes completos de odontología, de 200 preguntas cada uno, con la explicación de cada respuesta, las fichas para repasar y el resultado en PDF. La suscripción anual de 45 € incluye todas las especialidades de la red de enciclopedias médicas.",
        "Medpedia has 5 full dentistry exams, 200 questions each, with an explanation for every answer, the articles to revise and a PDF result. The €45 annual subscription covers every specialty in the medical encyclopedia network.")
    aprender = (f'<section class="ompfull" id="aprender"><div class="wrap ompband"><p class="eyebrow">{L("Aprende haciendo exámenes · Medpedia", "Learn by doing exams · Medpedia")}</p><h2>{L("Estudia odontología con 1.000 preguntas tipo test", "Study dentistry with 1,000 multiple-choice questions")}</h2>'
                f'<p>{E(mp_p)}</p><p class="ompbtns">{free}<a class="obtn mpgo" href="https://medpedia.net/cuenta/?banco=odontologia" target="_blank" rel="noopener">{L("Ver los 5 exámenes de 200 preguntas en Medpedia ↗", "See the 5 exams of 200 questions on Medpedia ↗")}</a></p>'
                f'<p class="mini">{L("Sin promesas de acreditación oficial. Las preguntas no sustituyen el temario de ningún examen oficial.", "No claim of official accreditation. The questions do not replace the syllabus of any official examination.")}</p></div></section>')

    # ----- fuentes y guías -----
    res_h = "".join(f'<a class="ores1" href="{u}" target="_blank" rel="noopener"><span>{E(L(a, b))}</span><strong>{E(L(c, d))}</strong><em>{L("Consultar fuente ↗", "Read source ↗")}</em></a>' for a, b, c, d, u in SOURCES)
    biblio = (f'<section class="osec" id="guias"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Fuentes y guías", "Sources & guidelines")}</p><h2>{L("La evidencia tiene que poder consultarse.", "Evidence should be available to read.")}</h2></div>'
              f'<p>{L("Acceso directo a organismos y documentos originales. Comprueba siempre la edición, el alcance, la población y la aplicación local de cada documento.", "Direct access to original organisations and documents. Always check the edition, scope, population and local applicability of each document.")}</p></div>'
              f'<div class="ores">{res_h}</div><p class="onote">{L("Los enlaces no implican aval ni colaboración de las entidades enlazadas.", "Links do not imply endorsement by or collaboration with the organisations listed.")} '
              f'<a href="{sec_url("guias")}">{L("Guías y sociedades científicas →", "Guidelines and scientific societies →")}</a> · <a href="{g["PROJECT"][lang][2][0]}/">{L("Todas las fuentes →", "All sources →")}</a></p></div></section>')

    # ----- estudiar y comprender -----
    LEARN = [("Atlas y anatomía", "Atlas & anatomy", "Dentición, tejidos, nervios, saliva y masticación.", "Dentition, tissues, nerves, saliva and chewing.", sec_url("boca-y-salud")),
             ("Del síntoma al diagnóstico", "From symptom to diagnosis", "Qué puede significar cada síntoma, qué pruebas aportan algo y cuándo derivar.", "What each symptom may mean, which tests help and when to refer.", sec_url("sintomas")),
             ("Historia de la odontología", "History of dentistry", "De Pierre Fauchard y su Le Chirurgien Dentiste (1728) a la anestesia, el flúor, la adhesión y los implantes.", "From Pierre Fauchard's Le Chirurgien Dentiste (1728) to anaesthesia, fluoride, adhesion and implants.", sec_url("historia")),
             ("Formación y autoevaluación", "Learning & self-assessment", "Exámenes tipo test para estudiantes de odontología, higiene bucodental, medicina y enfermería.", "Multiple-choice exams for students of dentistry, dental hygiene, medicine and nursing.", "#aprender")]
    learn_h = "".join(f'<article><span class="onum">0{i}</span><h3>{E(L(a, b))}</h3><p>{E(L(c, d))}</p><a href="{u}">{L("Explorar →", "Explore →")}</a></article>' for i, (a, b, c, d, u) in enumerate(LEARN, 1))
    estudiar = (f'<section class="osec" id="estudiar"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Estudiar y comprender", "Learn & understand")}</p><h2>{L("Del fundamento a la práctica.", "From foundations to practice.")}</h2></div>'
                f'<p>{L("Para estudiantes de odontología, higiene bucodental, medicina y enfermería, residentes y profesionales de atención primaria.", "For students of dentistry, dental hygiene, medicine and nursing, residents and primary care professionals.")}</p></div><div class="olearn">{learn_h}</div></div></section>')

    # ----- novedades y blog -----
    def mini(ses, nums):
        out = []
        sec = ses if es else S_EN[ses]
        for it in allsec.get(sec, []):
            if int(it["num"]) in nums:
                out.append(f'<a class="ocard" href="{sec}/{it["slug"]}/"><span class="otag">{E(it.get("grupo", ""))}</span><h3>{E(it["title"])}</h3><p>{E(it["desc"])}</p></a>')
        return "".join(out)
    nov = mini("novedades", [1, 2, 5])
    nov = (f'<section class="osec"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Novedades", "Advances")}</p><h2>{L("Lo último en odontología.", "The latest in dentistry.")}</h2></div>'
           f'<p>{L("Estudios clave, aprobaciones y límites de cada avance, contados con cifras y fechas.", "Key trials, approvals and the limits of each advance, with figures and dates.")}</p></div><div class="ocards2">{nov}</div>'
           f'<p class="omore"><a href="{sec_url("novedades")}">{L("Todas las novedades →", "All advances →")}</a></p></div></section>') if nov else ""
    posts = blog_posts(lang, g)[:3]
    bl = "".join(f'<a class="ocard" href="blog/{p["slug"]}/"><span class="otag">{g["fdate"](p["date"], lang)}</span><h3>{E(p["title"])}</h3><p>{E(p["desc"])}</p></a>' for p in posts)
    bl = (f'<section class="osec" id="blog"><div class="wrap"><div class="ohead"><div><p class="eyebrow">Blog</p><h2>{L("Para leer con calma.", "Worth reading slowly.")}</h2></div>'
          f'<p>{L("Entradas sobre temas de actualidad en salud oral, con sus fuentes.", "Posts on topical oral health questions, with their sources.")}</p></div><div class="ocards2">{bl}</div>'
          f'<p class="omore"><a href="blog/">{L("Todas las entradas →", "All posts →")}</a></p></div></section>') if bl else ""

    # ----- preguntas frecuentes -----
    P0, P1, P2 = (g["PROJECT"][lang][k][0] for k in range(3))
    faqs = [(L("¿Es una web de una clínica dental?", "Is this a dental clinic website?"), L("No. Oralpedia es una enciclopedia independiente de odontología y salud oral. No reserva citas, no recomienda clínicas, marcas ni tratamientos comerciales y no tiene publicidad.", "No. Oralpedia is an independent encyclopedia of dentistry and oral health. It takes no bookings, recommends no clinics, brands or commercial treatments and carries no advertising.")),
            (L("¿Odontología y cirugía maxilofacial son lo mismo?", "Are dentistry and maxillofacial surgery the same?"), L("Son ámbitos relacionados, pero no equivalentes. El cirujano oral y maxilofacial es un médico especialista; el dentista u odontólogo tiene su propia titulación. Las competencias y la formación dependen de cada país, y cada ficha explica quién hace qué.", "They are related but distinct. An oral and maxillofacial surgeon is a medical specialist; a dentist has a separate qualification. Scope and training depend on each country, and every article explains who does what.")),
            (L("¿Un implante siempre es la mejor opción?", "Is an implant always the best option?"), L("No. Conservar el diente, una prótesis convencional o un implante son alternativas que se comparan según el pronóstico, los riesgos, el coste, el mantenimiento y las preferencias de cada persona.", "No. Keeping the tooth, a conventional prosthesis or an implant are alternatives to be compared by prognosis, risks, cost, upkeep and personal preferences.")),
            (L("¿Puedo elegir un antibiótico con esta web?", "Can I choose an antibiotic using this website?"), L("No. La sección de fármacos explica indicaciones y seguridad, sin pautas ni dosis individuales. El dolor dental por sí solo no justifica un antibiótico: lo que lo resuelve es tratar la causa.", "No. The medicines section explains indications and safety without individual regimens or doses. Toothache alone does not justify an antibiotic: treating the cause is what resolves it.")),
            (L("¿Quién la escribe y quién la revisa?", "Who writes and reviews it?"), L("La escribe Alejandro Rosàs, médico de familia con más de 38 años en atención primaria. Cada ficha cita sus fuentes, muestra su fecha de actualización e indica si la revisión clínica independiente está pendiente.", "It is written by Alejandro Rosàs, a family physician with over 38 years in primary care. Every article cites its sources, shows its update date and says whether independent clinical review is still pending."))]
    faq_h = "".join(f'<details><summary>{E(a)}</summary><p>{E(b)}</p></details>' for a, b in faqs)
    faq = (f'<section class="osec" id="preguntas"><div class="wrap ofaq"><div><p class="eyebrow">{L("Preguntas frecuentes", "Frequently asked questions")}</p><h2>{L("Lo que conviene aclarar.", "A few things worth clarifying.")}</h2>'
           f'<p class="omore"><a href="{sec_url("preguntas-frecuentes")}">{L("Más preguntas frecuentes →", "More frequently asked questions →")}</a></p></div><div>{faq_h}</div></div></section>')

    # ----- red de pedias -----
    NET = [("Medpedia", "https://medpedia.net/"), ("Atención Primaria", "https://atencionprimaria.org/"), ("Cardiolopedia", "https://cardiolopedia.com/"), ("Dermatolopedia", "https://dermatolopedia.org/"), ("Enfermeria.si", "https://enfermeria.si/"), ("Epidemiopedia", "https://epidemiopedia.com/"), ("Farmacos.ai", "https://farmacos.ai/"), ("Gastroenteropedia", "https://gastroenteropedia.com/"), ("Geneticapedia", "https://geneticapedia.com/"), ("Gynecolopedia", "https://gynecolopedia.com/"), ("Hormonapedia", "https://hormonapedia.com/"), ("Medicapedia", "https://medicapedia.org/"), ("Microbiolopedia", "https://microbiolopedia.com/"), ("Neurolopedia", "https://neurolopedia.com/"), ("Oculopedia", "https://oculopedia.com/"), ("Oncolopedia", "https://oncolopedia.com/"), ("Pediatripedia", "https://pediatripedia.com/"), ("Psycholopedia", "https://psycholopedia.com/"), ("Pulmonopedia", "https://pulmonopedia.com/"), ("Rheumatopedia", "https://rheumatopedia.com/"), ("Uronephropedia", "https://uronephropedia.com/")]
    net_h = "".join(f'<a href="{u}" target="_blank" rel="noopener">{a}</a>' for a, u in NET)
    red = (f'<section class="osec" id="red"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("La red de pedias médicas", "The medical encyclopedia network")}</p><h2>{L("Una boca, un cuerpo, una red.", "One mouth, one body, one network.")}</h2></div>'
           f'<p>{L("La diabetes, el corazón, los fármacos, las infecciones y el cáncer se cruzan con la boca. La red conecta cada especialidad; Medpedia reúne la formación.", "Diabetes, the heart, medicines, infections and cancer all meet in the mouth. The network connects each specialty; Medpedia brings the training together.")}</p></div>'
           f'<div class="onet">{net_h}</div></div></section>')

    # ----- responsabilidad editorial -----
    editorial = (f'<section class="osec" id="proyecto"><div class="wrap"><aside class="oedit"><div><h2>{L("Una enciclopedia con responsabilidad editorial.", "An encyclopedia with editorial responsibility.")}</h2>'
                 f'<p>{L("Autor identificado, fuentes enlazadas en cada ficha, fecha real de actualización y el estado de la revisión clínica independiente indicado ficha a ficha. Distingue cribado de diagnóstico y lo que hace cada profesional. Independiente de clínicas, aseguradoras y marcas: sin publicidad ni tratamientos patrocinados, y los enlaces a organismos no implican su aval.", "A named author, linked sources in every article, genuine update dates and the status of independent clinical review shown article by article. It separates screening from diagnosis and explains what each professional does. Independent of clinics, insurers and brands: no advertising or sponsored treatments, and links to organisations do not imply their endorsement.")}</p>'
                 f'<p><a href="{P0}/">{L("Quién está detrás →", "About →")}</a> · <a href="{P2}/">{L("Fuentes →", "Sources →")}</a></p></div>'
                 f'<a class="obtn" href="{P1}/">{L("Ver el enfoque editorial", "Read the editorial approach")}</a></aside></div></section>')

    body = ('<div class="och">' + hero + clinical + sintomas + higiene + mapa + mapa_js + aprender + bl + odonto + odonto_js + general + etapas + decisiones
            + estudiar + nov + faq + red + editorial + '</div>')
    title = L("Oralpedia · Conocer la boca. Cuidar la salud: odontología y salud oral", "Oralpedia · Understand the mouth. Care for your health: dentistry and oral health")
    desc = L("Conocer la boca. Cuidar la salud. Enciclopedia de odontología y salud oral en español y en inglés: higiene bucodental, síntomas, enfermedades de dientes, encías y mucosa, la boca y la salud general, urgencias dentales, pruebas, tratamientos y fármacos, con fuentes científicas actuales.",
             "Understand the mouth. Care for your health. An encyclopedia of dentistry and oral health in English and Spanish: oral hygiene, symptoms, diseases of the teeth, gums and mucosa, the mouth and general health, dental emergencies, tests, treatments and medicines, with up-to-date scientific sources.")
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
    title = "Blog de Oralpedia" if es else "Oralpedia blog"
    desc = ("Entradas sobre salud oral: estudios recientes explicados, dolor de muelas y antibióticos, encías, flúor, mitos frecuentes e historia de la odontología. Las entradas anteriores se conservan siempre."
            if es else "Posts on oral health: recent studies explained, toothache and antibiotics, gums, fluoride, common myths and the history of dentistry. Older posts always stay.")
    body = (f'<header class="phead wrap"><span class="eyebrow">Blog</span><h1>{title}</h1><p class="lead">{desc}</p><p><a href="./feed.xml">RSS</a></p></header>'
            f'<section class="wrap section" style="padding-top:0"><div class="grid">{"".join(cards)}</div></section>')
    g["write"](path + "index.html", g["page"](lang, path, title, desc, body, alt=("en/blog/" if es else "blog/")))
    site = g["SITE"]
    items = "".join(f'<item><title>{esc(p["title"])}</title><link>{site}{lp}blog/{p["slug"]}/</link><guid>{site}{lp}blog/{p["slug"]}/</guid><pubDate>{p["date"]}</pubDate><description>{esc(p["desc"])}</description></item>' for p in posts[:30])
    rss = f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{title}</title><link>{site}{lp}blog/</link><description>{esc(desc)}</description><language>{lang}</language>{items}</channel></rss>'
    os.makedirs(os.path.join(g["OUT"], path), exist_ok=True)
    open(os.path.join(g["OUT"], path, "feed.xml"), "w", encoding="utf-8").write(rss)


