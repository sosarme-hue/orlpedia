"""Páginas especiales: portada, historia, glosario, quiz, blog, fuentes, proyecto y 404."""
import html, json, os, re, runpy, unicodedata
from email.utils import format_datetime
from datetime import datetime, timezone

esc = html.escape


def slugify(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


L = {
    "es": dict(hist="historia", glos="glosario", fuentes="fuentes",
               eyebrow="Microbiología humana · Enfermedades infecciosas", h1="Comprender los microbios. <em>Entender las infecciones.</em>",
               lead="Una mirada integrada al microorganismo, al huésped y a la enfermedad: bacterias, virus, hongos y parásitos, las infecciones que causan, las pruebas diagnósticas explicadas a fondo, las guías de actuación vigentes, los antibióticos y las vacunas. Del laboratorio a la consulta, en español e inglés y con fuentes en cada página.",
               note="1928: Alexander Fleming volvió de vacaciones a su laboratorio del St Mary's de Londres y vio que un moho había detenido el crecimiento de sus estafilococos. Así empezó la historia de la penicilina.",
               ph="Busca un microorganismo, una infección, una prueba…", btn="Buscar", qtry="Prueba con:", qchips=["tuberculosis", "Candida", "VIH", "malaria", "hemocultivos", "amoxicilina"],
               trust=["Bacterias", "Virus", "Hongos", "Parásitos", "Con fuentes · Escrita por un médico · Gratuita"],
               core_e="De la infección al tratamiento", core_h="Enfermedad. Diagnóstico. Tratamiento.", core_p="Qué le hace el microbio a la persona, cómo se demuestra y cómo se trata, con el resto de secciones a un clic.",
               worlds_e="Cuatro mundos, una misma salud", worlds_h="Explora los microorganismos",
               worlds={"Bacterias": ("b", "De la microbiota a la infección invasiva"), "Virus": ("v", "Respiratorios, sistémicos y persistentes"), "Hongos": ("f", "Micosis superficiales e invasivas"), "Parásitos": ("p", "Protozoos, helmintos y ectoparásitos")},
               cat_h="Fichas de microorganismos", cat_p="Los principales agentes que infectan al ser humano. Busca en español o en inglés, filtra por tipo y abre cada ficha: qué es, qué enfermedades causa, cómo se diagnostica, cómo se trata y cómo se previene.",
               cat_ph="Filtrar: tuberculosis, Candida, VIH, malaria…", cat_all="Todos", cat_more="Ver los {n} microorganismos", cat_btn="Ver las fichas por grupos →",
               clin_e="Del síntoma al agente", clin_h="Enfermedades y contextos clínicos", clin_p="El diagnóstico empieza por la persona y el lugar de la infección. Cada área reúne las fichas de las infecciones que la afectan.",
               hub_e="Dos áreas prioritarias", hub_h="COVID-19 y VIH/sida", hub_p="Ocho claves para cada área: diagnóstico, tratamiento, prevención y seguimiento. Despliega cada tema para leer el resumen y sigue el enlace a la ficha completa.",
               covid_sub="De la infección aguda a la condición pos-COVID.", hiv_t="VIH / sida", hiv_sub="Prevención, tratamiento y vida con VIH, sin estigma.", hub_more="Leer la ficha →",
               diag_e="Más allá de un resultado", diag_h="Diagnóstico integrado", diag_p="Microbiología, inmunología, imagen, anatomía patológica y procedimientos. Cada técnica responde a una pregunta diferente.",
               diag_call="Una prueba no sustituye al razonamiento clínico. La calidad de la muestra, el momento de la toma y la situación del paciente forman parte del diagnóstico.",
               ther_e="Tratar al paciente y controlar el foco", ther_h="Tratamiento y resistencias", ther_p="La elección depende del agente, del huésped, del foco y de la epidemiología local. Aquí no hay pautas ni dosis individuales: eso lo decide tu equipo médico.",
               prev_e="Anticiparse a la infección", prev_h="Prevención y salud pública", prev_p="De la vacunación y la salud sexual al control de brotes y la relación entre la salud humana, animal y ambiental.",
               doors_e="Tres formas de entrar", doors_h="¿Qué necesitas hoy?",
               doors=[("Quiero entender un diagnóstico", "Enfermedades infecciosas", "enfermedades/", [("enfermedades/neumonia-adquirida-en-la-comunidad/", "Neumonía"), ("enfermedades/infeccion-urinaria/", "Infección urinaria"), ("enfermedades/infeccion-por-vih/", "VIH"), ("enfermedades/gastroenteritis-aguda/", "Gastroenteritis"), ("enfermedades/", "Ver todas →")]),
                      ("Me han hecho una prueba", "Entender los resultados", "diagnostico/", [("diagnostico/antibiograma-y-cmi/", "Antibiograma"), ("diagnostico/pcr-y-pruebas-moleculares/", "PCR"), ("diagnostico/serologia/", "Serología"), ("diagnostico/urocultivo/", "Urocultivo"), ("valores-normales/", "Valores normales →")]),
                      ("¿Cómo se trata?", "Guías de actuación", "guias-de-actuacion/", [("guias-de-actuacion/sepsis/", "Sepsis"), ("guias-de-actuacion/neumonia-adquirida-en-la-comunidad/", "Neumonía"), ("guias-de-actuacion/infeccion-urinaria/", "Infección urinaria"), ("guias-de-actuacion/vih/", "VIH"), ("guias-de-actuacion/", "Todas las guías →")])],
               res_h="Un positivo no es<br>siempre una infección.", res_p="Una PCR puede detectar restos de material genético cuando la infección ya pasó; un cultivo de orina positivo sin síntomas casi nunca se trata; una IgM aislada puede ser un falso positivo. Distinguir infección, colonización y contaminación es la mitad del diagnóstico.", res_btn="Cultivo o PCR positivos sin síntomas", res_link="preguntas-frecuentes/pcr-positiva-sin-sintomas/",
               fam_e="Señales de alarma", fam_h="Cuándo no hay que esperar", fam_p="Fiebre con manchas en la piel que no desaparecen al presionar, rigidez de nuca, confusión o somnolencia, dificultad para respirar, piel fría y moteada, fiebre tras viajar a una zona de malaria, fiebre durante la quimioterapia o un dolor desproporcionado en una herida: llama al 112 o acude a urgencias.", fam_btn="Cuándo ir a urgencias con fiebre", fam_link="preguntas-frecuentes/cuando-ir-a-urgencias-con-fiebre/",
               map_e="Áreas principales", map_h="Más puertas a la microbiología",
               hist_e="Una ciencia con historia", hist_h="De Leeuwenhoek a las vacunas de ARNm", hist_btn="Ver la historia completa →",
               blog_e="Blog", blog_h="Últimos artículos", blog_btn="Todas las entradas →",
               rec_e="Aprender con criterio", rec_h="Para repasar y jugar",
               rec=[("glosario/", "Glosario", "Las palabras de un informe de microbiología, de un antibiograma o de una serología, explicadas en una o dos frases."), ("quiz/", "Quiz", "Diez preguntas al día, por tema, con la explicación de cada respuesta."), ("preguntas-frecuentes/", "Preguntas frecuentes", "Respuestas cortas a las dudas más habituales: fiebre, antibióticos, contagio, vacunas, mordeduras y garrapatas.")],
               src_e="Trazabilidad de la información", src_h="Fuentes y guías de referencia", src_p="Selección preferente de documentos de 2022-2026 y recursos oficiales vivos. Cada enlace lleva al documento o a su versión actual.",
               src_list=[("IDSA / ASM", "2024", "Guía de utilización del laboratorio de microbiología", "https://www.idsociety.org/practice-guideline/laboratory-diagnosis-of-infectious-diseases/"),
                         ("OMS", "2025", "Manejo clínico de la COVID-19 · guía viva", "https://www.who.int/publications/i/item/b09467"),
                         ("NIH ClinicalInfo", "Guía viva", "VIH: infecciones oportunistas en adultos y adolescentes", "https://clinicalinfo.hiv.gov/en/guidelines/hiv-clinical-guidelines-adult-and-adolescent-opportunistic-infections"),
                         ("NIH ClinicalInfo", "Recurso", "Indetectable = intransmisible", "https://clinicalinfo.hiv.gov/en/glossary/undetectable-untransmittable-uu"),
                         ("EUCAST", "2026", "Puntos de corte clínicos y su interpretación", "https://www.eucast.org/bacteria/clinical-breakpoints-and-interpretation/clinical-breakpoint-tables/"),
                         ("IDSA", "Vigente", "Tratamiento de las infecciones por gramnegativos resistentes", "https://www.idsociety.org/practice-guideline/amr-guidance/"),
                         ("OMS", "2025", "Tuberculosis: tratamiento y cuidados", "https://www.who.int/publications/i/item/9789240125124"),
                         ("OMS", "2022", "Lista de hongos patógenos prioritarios", "https://www.who.int/publications/i/item/9789240060241")],
               src_note2="Las guías vivas cambian. Un informe de prioridades no es una guía de tratamiento, y las recomendaciones se adaptan a cada país y a cada paciente.",
               consult="Consultar", fuentes_btn="Todas las fuentes →",
               fuentes_title="Fuentes y biblioteca de microbiología e infecciones", fuentes_desc="Guías vigentes, organismos de vigilancia, sociedades científicas, agencias del medicamento, bases de datos, historia y asociaciones de pacientes donde ampliar información fiable sobre microbios e infecciones.",
               src_note="Las bases de datos localizan la evidencia, pero no son evidencia por sí mismas. Una fuente fiable no sustituye a tu equipo médico: si un síntoma, un resultado o una noticia te preocupa, coméntalo en tu centro de salud.",
               libros_h="Biblioteca de referencia", libros_p="Manuales y obras de consulta en los que nos apoyamos para escribir y revisar los contenidos.",
               who_t="Quién está detrás", who_h="Creada por un médico de familia",
               who_p="Alejandro Rosàs, médico de familia con <b>más de 38 años de experiencia en atención primaria</b> y especialista en Medicina Preventiva y Salud Pública. Colegiado en Barcelona, n.º 28574.",
               who_btn="Conocer al autor", ed_t="Rigor, claridad y contexto", ed_h="Sin alarmismo ni remedios milagro",
               ed_p="Ni antibióticos «por si acaso», ni curas que «refuerzan las defensas», ni miedo a las vacunas. Explicamos la evidencia, sus límites y cuándo consultar, sin estigma.", ed_btn="Nuestro enfoque editorial",
               hist_title="Historia de la microbiología y las enfermedades infecciosas", hist_desc="Una línea de tiempo de la microbiología, de las grandes epidemias y los animálculos de Leeuwenhoek a Jenner, Pasteur, Koch, Fleming, la erradicación de la viruela, el VIH, la PCR, CRISPR y las vacunas de ARNm.",
               glos_title="Glosario de microbiología e infecciones", quiz_title="¿Cuánto sabes de microbios e infecciones?", blog_title="Blog de Microbiolopedia",
               blog_desc="Historias, novedades y explicaciones de noticias sobre microbios, infecciones, antibióticos y vacunas, sin tecnicismos.",
               photo_alt="Alexander Fleming, con bata blanca y pajarita, examina una placa de cultivo en su mesa del laboratorio del St Mary's Hospital de Londres en 1943", photo_t="Alexander Fleming",
               photo_c='Alexander Fleming en su laboratorio del St Mary\'s Hospital de Londres, 1943. Fotografía del Ministerio de Información británico (Imperial War Museum, TR 1468). Dominio público, vía <a href="@@PAGE@@" rel="noopener">Wikimedia Commons</a>.',
               q_daily="Quiz diario", q_all="Todas", p404="Página no encontrada", p404d="La página que buscas no existe o ha cambiado de dirección.", back="Volver a la portada",
               pause="Pausar fotos", play="Reanudar fotos", photo_badge="Londres, 1943", photo_link="blog/alexander-fleming-la-imagen-de-la-portada/",
               glos_desc="{n} términos de microbiología e infecciones explicados de forma breve y clara, de «aerobio» a «zoonosis»."),
    "en": dict(hist="history", glos="glossary", fuentes="sources",
               eyebrow="Human microbiology · Infectious diseases", h1="Understand microbes. <em>Understand infections.</em>",
               lead="An integrated view of the microorganism, the host and the disease: bacteria, viruses, fungi and parasites, the infections they cause, diagnostic tests explained in depth, current treatment guides, antibiotics and vaccines. From the laboratory to the clinic, in Spanish and English, with sources on every page.",
               note="1928: Alexander Fleming came back from holiday to his laboratory at St Mary's in London and noticed that a mould had stopped his staphylococci from growing. The story of penicillin had begun.",
               photo_alt="Alexander Fleming, in a white coat and bow tie, examines a culture plate at his bench in the laboratory of St Mary's Hospital, London, in 1943", photo_t="Alexander Fleming",
               photo_c='Alexander Fleming in his laboratory at St Mary\'s Hospital, London, 1943. Photograph by the British Ministry of Information (Imperial War Museum, TR 1468). Public domain, via <a href="@@PAGE@@" rel="noopener">Wikimedia Commons</a>.',
               who_t="About", who_h="Created by a family doctor",
               who_p="Alejandro Rosàs, a family physician with <b>over 38 years in primary care</b> and a specialist in Preventive Medicine and Public Health. Licensed in Barcelona, no. 28574.",
               ph="Search a microorganism, an infection, a test…", btn="Search", qtry="Try:", qchips=["tuberculosis", "Candida", "HIV", "malaria", "blood cultures", "amoxicillin"],
               trust=["Bacteria", "Viruses", "Fungi", "Parasites", "With sources · Written by a doctor · Free"],
               core_e="From infection to treatment", core_h="Disease. Diagnosis. Treatment.", core_p="What the microbe does to the person, how it is proven and how it is treated, with every other section one click away.",
               worlds_e="Four worlds, one shared health", worlds_h="Explore microorganisms",
               worlds={"Bacterias": ("b", "From microbiota to invasive infection"), "Virus": ("v", "Respiratory, systemic and persistent"), "Hongos": ("f", "Superficial and invasive mycoses"), "Parásitos": ("p", "Protozoa, helminths and ectoparasites")},
               cat_h="Microorganism profiles", cat_p="The main organisms that infect humans. Search in English or Spanish, filter by type and open each profile: what it is, which diseases it causes, how it is diagnosed, treated and prevented.",
               cat_ph="Filter: tuberculosis, Candida, HIV, malaria…", cat_all="All", cat_more="Show all {n} microorganisms", cat_btn="Browse profiles by group →",
               clin_e="From the symptom to the pathogen", clin_h="Diseases and clinical settings", clin_p="Diagnosis starts with the person and the site of infection. Each area gathers the articles on the infections that affect it.",
               hub_e="Two priority areas", hub_h="COVID-19 and HIV/AIDS", hub_p="Eight essentials for each area: diagnosis, treatment, prevention and follow-up. Expand each topic to read the summary and follow the link to the full article.",
               covid_sub="From acute infection to post-COVID condition.", hiv_t="HIV / AIDS", hiv_sub="Prevention, treatment and living with HIV, without stigma.", hub_more="Read the article →",
               diag_e="Beyond a test result", diag_h="Integrated diagnosis", diag_p="Microbiology, immunology, imaging, pathology and procedures. Each technique answers a different question.",
               diag_call="A test does not replace clinical reasoning. Specimen quality, collection timing and the patient's condition are part of the diagnosis.",
               ther_e="Treat the patient and control the source", ther_h="Treatment and resistance", ther_p="The choice depends on the organism, the host, the site of infection and local epidemiology. There are no individual regimens or doses here: your healthcare team decides those.",
               prev_e="Preventing infection", prev_h="Prevention and public health", prev_p="From vaccination and sexual health to outbreak control and the links between human, animal and environmental health.",
               doors_e="Three ways in", doors_h="What do you need today?",
               doors=[("I want to understand a diagnosis", "Infectious diseases", "enfermedades/", [("enfermedades/neumonia-adquirida-en-la-comunidad/", "Pneumonia"), ("enfermedades/infeccion-urinaria/", "Urinary infection"), ("enfermedades/infeccion-por-vih/", "HIV"), ("enfermedades/gastroenteritis-aguda/", "Gastroenteritis"), ("enfermedades/", "See all →")]),
                      ("I have had a test", "Understanding the results", "diagnostico/", [("diagnostico/antibiograma-y-cmi/", "Susceptibility testing"), ("diagnostico/pcr-y-pruebas-moleculares/", "PCR"), ("diagnostico/serologia/", "Serology"), ("diagnostico/urocultivo/", "Urine culture"), ("valores-normales/", "Normal values →")]),
                      ("How is it treated?", "Treatment guides", "guias-de-actuacion/", [("guias-de-actuacion/sepsis/", "Sepsis"), ("guias-de-actuacion/neumonia-adquirida-en-la-comunidad/", "Pneumonia"), ("guias-de-actuacion/infeccion-urinaria/", "Urinary infection"), ("guias-de-actuacion/vih/", "HIV"), ("guias-de-actuacion/", "All guides →")])],
               res_h="A positive is not<br>always an infection.", res_p="A PCR can pick up leftover genetic material after the infection has gone; a positive urine culture without symptoms is almost never treated; an isolated IgM can be a false positive. Telling infection, colonisation and contamination apart is half the diagnosis.", res_btn="Positive culture or PCR without symptoms", res_link="preguntas-frecuentes/pcr-positiva-sin-sintomas/",
               fam_e="Warning signs", fam_h="When not to wait", fam_p="Fever with a rash that does not fade when pressed, a stiff neck, confusion or drowsiness, difficulty breathing, cold mottled skin, fever after visiting a malaria area, fever during chemotherapy or pain out of proportion to a wound: call emergency services or go to A&E.", fam_btn="When fever needs A&E", fam_link="preguntas-frecuentes/cuando-ir-a-urgencias-con-fiebre/",
               hist_e="A science with a history", hist_h="From Leeuwenhoek to mRNA vaccines", hist_btn="Full timeline →",
               blog_e="Blog", blog_h="Latest posts", blog_btn="All posts →",
               rec_e="Learn with understanding", rec_h="Review and play",
               rec=[("glosario/", "Glossary", "The words in a microbiology report, a susceptibility test or a serology result, explained in one or two sentences."), ("quiz/", "Quiz", "Ten questions a day, by topic, with an explanation for each answer."), ("preguntas-frecuentes/", "FAQ", "Short answers to common questions: fever, antibiotics, how long you are infectious, vaccines, bites and ticks.")],
               src_e="Traceable information", src_h="Reference sources and guidelines", src_p="Priority given to 2022-2026 documents and official living resources. Each link leads to the document or its current version.",
               src_list=[("IDSA / ASM", "2024", "Guide to utilization of the microbiology laboratory", "https://www.idsociety.org/practice-guideline/laboratory-diagnosis-of-infectious-diseases/"),
                         ("WHO", "2025", "Clinical management of COVID-19 · living guideline", "https://www.who.int/publications/i/item/b09467"),
                         ("NIH ClinicalInfo", "Living guideline", "HIV: adult and adolescent opportunistic infections", "https://clinicalinfo.hiv.gov/en/guidelines/hiv-clinical-guidelines-adult-and-adolescent-opportunistic-infections"),
                         ("NIH ClinicalInfo", "Resource", "Undetectable = untransmittable", "https://clinicalinfo.hiv.gov/en/glossary/undetectable-untransmittable-uu"),
                         ("EUCAST", "2026", "Clinical breakpoints and interpretation", "https://www.eucast.org/bacteria/clinical-breakpoints-and-interpretation/clinical-breakpoint-tables/"),
                         ("IDSA", "Current", "Treatment of antimicrobial-resistant Gram-negative infections", "https://www.idsociety.org/practice-guideline/amr-guidance/"),
                         ("WHO", "2025", "Tuberculosis: treatment and care", "https://www.who.int/publications/i/item/9789240125124"),
                         ("WHO", "2022", "Fungal priority pathogens list", "https://www.who.int/publications/i/item/9789240060241")],
               src_note2="Living guidelines change. A priority-setting report is not a treatment guideline, and recommendations are adapted to each country and patient.",
               consult="See", fuentes_btn="All sources →",
               ed_t="Rigour, clarity and context", ed_h="No alarmism, no miracle cures", ed_p="No antibiotics «just in case», no remedies that «boost your immunity», no fear of vaccines. We explain the evidence, its limits and when to see a doctor, without stigma.", ed_btn="Our editorial approach",
               w={"fichas": "articles", "art": "articles", "chips": [("historia", "History"), ("glosario", "Glossary"), ("fuentes", "Sources")], "all": "All topics", "more": "More topics:", "rec": "Resource", "open": "Open", "in_es": " · in Spanish"},
               title="Microbiolopedia · An encyclopedia of human microbiology and infectious diseases",
               who_btn="About the author", map_e="Main areas", map_h="More doors into microbiology", map_p="Twelve sections, from the basics to the newest treatments.",
               p404="Page not found", p404d="The page you are looking for does not exist or has moved.", back="Back to the home page", photo_badge="London, 1943", photo_link="blog/alexander-fleming-la-imagen-de-la-portada/",
               pause="Pause photos", play="Resume photos",
               hist_title="History of microbiology and infectious diseases", hist_desc="A timeline of microbiology, from the great epidemics and Leeuwenhoek's animalcules to Jenner, Pasteur, Koch, Fleming, the eradication of smallpox, HIV, PCR, CRISPR and mRNA vaccines.",
               glos_title="Microbiology and infection glossary", glos_desc="{n} microbiology and infection terms explained briefly and clearly, from «aerobe» to «zoonosis».",
               quiz_title="How much do you know about microbes and infections?", blog_title="Microbiolopedia blog",
               blog_desc="Stories, news and plain-language explanations about microbes, infections, antibiotics and vaccines.",
               fuentes_title="Sources and microbiology library", fuentes_desc="Current guidelines, surveillance bodies, scientific societies, medicines agencies, databases, history and patient organisations where you can read more reliable information about microbes and infections.",
               src_note="Databases help you find the evidence, but they are not evidence in themselves. A reliable source does not replace your healthcare team: if a symptom, a result or a news story worries you, talk to your doctor.",
               libros_h="Reference library", libros_p="Textbooks and reference works we rely on to write and review our content.",
               q_daily="Daily quiz", q_all="All"),
}
L["es"]["w"] = {}

# Bloques de la propuesta de portada de Alex (Microbiolopedia_Home_ES_EN.html), enlazados a las fichas.
# (título ES, título EN, texto ES, texto EN, ficha)
COVID = [
    ("Qué es y cómo se transmite", "Disease and transmission", "El SARS-CoV-2 causa la COVID-19. La transmisión es respiratoria y el riesgo depende del contacto, la ventilación y el contexto epidemiológico.", "SARS-CoV-2 causes COVID-19. Transmission is respiratory and risk depends on contact, ventilation and epidemiological context.", "enfermedades/covid-19"),
    ("Diagnóstico y pruebas", "Diagnosis and testing", "La PCR y los test de antígenos rinden de forma diferente. Un antígeno negativo no siempre descarta la infección, y la serología no sirve para diagnosticar la infección aguda.", "PCR and antigen tests perform differently. A negative antigen test does not always rule out infection, and serology is not used to diagnose acute infection.", "diagnostico/test-de-antigenos-y-pruebas-rapidas"),
    ("Gravedad y grupos vulnerables", "Severity and vulnerable groups", "La edad, las enfermedades crónicas y la inmunosupresión aumentan el riesgo. La falta de aire intensa, la confusión o el empeoramiento rápido requieren valoración urgente.", "Age, chronic conditions and immunosuppression increase risk. Severe breathlessness, confusion or rapid deterioration need urgent assessment.", "enfermedades/covid-19-grave-y-hospitalizacion"),
    ("Tratamiento y seguridad", "Treatment and safety", "La indicación de antivirales depende del riesgo, del tiempo de evolución, de las interacciones y de la función de los órganos, según la guía vigente y la autorización local.", "Antiviral eligibility depends on risk, symptom duration, interactions and organ function, following current guidance and local authorisation.", "farmacos/antivirales-de-la-gripe-y-la-covid"),
    ("Antibióticos y coinfección", "Antibiotics and coinfection", "La OMS (2025) desaconseja los antibióticos empíricos cuando la sospecha de infección bacteriana añadida es baja, tanto en la COVID-19 leve como en la grave.", "WHO (2025) recommends against empirical antibiotics when suspicion of concurrent bacterial infection is low, in both non-severe and severe COVID-19.", "guias-de-actuacion/covid-19"),
    ("Vacunación e inmunidad", "Vaccination and immunity", "Los calendarios, las vacunas adaptadas y los grupos recomendados cambian cada temporada: consulta las recomendaciones oficiales vigentes.", "Schedules, adapted vaccines and recommended groups change every season: check current official recommendations.", "prevencion/calendario-de-vacunacion"),
    ("Condición pos-COVID", "Post-COVID condition", "Los síntomas persistentes requieren valoración individual y diagnóstico diferencial; el abordaje puede incluir rehabilitación adaptada y atención multidisciplinar.", "Persistent symptoms need individual assessment and differential diagnosis; care may include adapted rehabilitation and multidisciplinary support.", "enfermedades/condicion-post-covid"),
    ("Embarazo e inmunosupresión", "Pregnancy and immunosuppression", "La valoración del riesgo, la prevención y el tratamiento se adaptan a cada situación. Un análisis inmunológico aislado no resume toda la protección frente a la enfermedad.", "Risk assessment, prevention and treatment are adapted to each situation. A single immunological test does not summarise all protection against disease.", "enfermedades/covid-19-en-ninos-embarazo-e-inmunodeprimidos"),
]
HIV = [
    ("VIH y sida no son sinónimos", "HIV and AIDS are not synonyms", "El VIH es la infección; el sida es una fase avanzada definida por criterios clínicos o inmunológicos. El tratamiento cambia por completo la evolución.", "HIV is the infection; AIDS is an advanced stage defined by clinical or immunological criteria. Treatment completely changes the course.", "enfermedades/sida-y-vih-avanzado"),
    ("Pruebas y confirmación", "Testing and confirmation", "Pruebas combinadas de antígeno y anticuerpos con algoritmos de confirmación, y pruebas moleculares en situaciones concretas. El periodo ventana depende de la técnica.", "Combined antigen/antibody tests with confirmatory algorithms, and molecular tests in selected situations. The window period depends on the test.", "diagnostico/pruebas-del-vih-carga-viral-y-cd4"),
    ("Carga viral y CD4", "Viral load and CD4", "La carga viral mide la respuesta al tratamiento; los CD4, el estado inmunitario y la necesidad de algunas profilaxis. Miden cosas distintas.", "Viral load measures response to treatment; CD4 shows immune status and the need for some prophylaxis. They measure different things.", "valores-normales/cd4-y-carga-viral-valores"),
    ("Tratamiento antirretroviral", "Antiretroviral therapy", "Se elige de forma individual según resistencias, otras enfermedades, interacciones, hepatitis y preferencias. La adherencia y el seguimiento son esenciales.", "Chosen individually according to resistance, other conditions, interactions, hepatitis and preferences. Adherence and follow-up are essential.", "tratamientos/terapia-antirretroviral"),
    ("Indetectable = intransmisible", "Undetectable = untransmittable", "Con tratamiento y carga viral indetectable mantenida, el VIH no se transmite por vía sexual. La afirmación se refiere específicamente a la transmisión sexual.", "With treatment and a sustained undetectable viral load, HIV is not transmitted sexually. The statement refers specifically to sexual transmission.", "preguntas-frecuentes/indetectable-intransmisible"),
    ("PrEP y PEP", "PrEP and PEP", "La PrEP previene antes de las exposiciones; la PEP se valora con urgencia después de una exposición de riesgo, idealmente en las primeras horas. No son intercambiables.", "PrEP prevents infection before exposures; PEP needs urgent assessment after a risky exposure, ideally within hours. They are not interchangeable.", "guias-de-actuacion/prep-y-pep-del-vih"),
    ("Infecciones oportunistas", "Opportunistic infections", "Tuberculosis, neumonía por Pneumocystis, toxoplasmosis, criptococosis, CMV y otras: el diagnóstico, el tratamiento y la profilaxis dependen de los CD4.", "TB, Pneumocystis pneumonia, toxoplasmosis, cryptococcosis, CMV and others: diagnosis, treatment and prophylaxis depend on the CD4 count.", "enfermedades/infecciones-oportunistas-en-el-vih"),
    ("Vivir con VIH", "Living with HIV", "Salud sexual, embarazo, envejecimiento, salud mental, vacunas y coinfecciones. Información sin estigma, con confidencialidad y decisiones compartidas.", "Sexual health, pregnancy, ageing, mental health, vaccines and coinfections. Non-stigmatising information, with confidentiality and shared decisions.", "enfermedades/vivir-con-vih"),
]
DIAG = [
    ("La muestra importa", "The specimen matters", "Localización, volumen, recipiente y transporte adecuados. Una muestra contaminada puede llevar a un diagnóstico erróneo.", "The right site, volume, container and transport. A contaminated specimen can lead to a wrong diagnosis.", "diagnostico/toma-y-transporte-de-muestras"),
    ("Microscopía y tinciones", "Microscopy and stains", "El Gram, las tinciones de micobacterias y el examen de parásitos y hongos orientan rápido, pero su sensibilidad depende de la muestra y de la carga.", "Gram, mycobacterial stains and parasite and fungal examination give quick clues; sensitivity depends on the specimen and the organism burden.", "diagnostico/tincion-de-gram-y-microscopia"),
    ("Cultivo e identificación", "Culture and identification", "Cultivos bacterianos, micológicos y de micobacterias, identificación por MALDI-TOF. Algunos microorganismos necesitan condiciones especiales.", "Bacterial, fungal and mycobacterial cultures, identification by MALDI-TOF. Some organisms need special conditions.", "diagnostico/cultivo-e-identificacion-maldi-tof"),
    ("Hemocultivos", "Blood cultures", "Volumen, número de tomas y momento clínico. Distinguir contaminación de bacteriemia requiere contexto: un resultado aislado no basta.", "Volume, number of sets and clinical timing. Telling contamination from bloodstream infection needs context: a single result is not enough.", "diagnostico/hemocultivos"),
    ("PCR y otras pruebas moleculares", "PCR and other NAATs", "Detectan material genético. Un positivo no demuestra siempre microorganismos vivos ni explica por sí solo los síntomas.", "They detect genetic material. A positive result does not always mean live organisms or explain symptoms on its own.", "diagnostico/pcr-y-pruebas-moleculares"),
    ("Antígenos", "Antigen tests", "Pruebas rápidas, antígenos en orina y antígenos fúngicos: su utilidad y sus límites varían según el agente y la fase de la enfermedad.", "Rapid tests, urinary antigens and fungal antigens: usefulness and limits vary by organism and disease stage.", "diagnostico/test-de-antigenos-y-pruebas-rapidas"),
    ("Serología", "Serology", "Periodo ventana, vacunación previa, reactividad cruzada y confirmación. Una IgM positiva aislada no demuestra necesariamente una infección reciente.", "Window period, previous vaccination, cross-reactivity and confirmation. An isolated positive IgM does not necessarily prove recent infection.", "diagnostico/serologia"),
    ("Sensibilidad y resistencia", "Susceptibility and resistance", "Antibiograma, CMI y mecanismos de resistencia. En EUCAST, la «I» significa «sensible con exposición incrementada», no «intermedio».", "Susceptibility testing, MICs and resistance mechanisms. In EUCAST, «I» means «susceptible, increased exposure», not «intermediate».", "diagnostico/antibiograma-y-cmi"),
    ("Biomarcadores", "Biomarkers", "La proteína C reactiva y la procalcitonina ayudan a valorar la gravedad y a decidir cuándo parar un antibiótico, pero no identifican al microbio.", "C-reactive protein and procalcitonin help assess severity and decide when to stop an antibiotic, but do not identify the organism.", "diagnostico/pcr-procalcitonina-y-biomarcadores"),
    ("Imagen", "Imaging", "Radiografía, ecografía, TC, resonancia, PET y ecocardiografía localizan el foco y las complicaciones y guían las punciones, pero no siempre identifican el agente.", "X-ray, ultrasound, CT, MRI, PET and echocardiography locate the focus and complications and guide procedures, but do not always identify the organism.", "diagnostico/imagen-en-infecciones"),
    ("Biopsia e histopatología", "Biopsy and histopathology", "Tejido para histología, tinciones y microbiología. Hay que coordinarlo antes de fijar la muestra: el formol impide el cultivo.", "Tissue for histology, stains and microbiology. Plan before fixation: formalin prevents culture.", "diagnostico/biopsia-e-histopatologia"),
    ("Punción y líquidos", "Aspiration and body fluids", "Líquido cefalorraquídeo, pleural, articular o abscesos según el caso. El drenaje puede diagnosticar y, a la vez, controlar el foco.", "Cerebrospinal, pleural, joint fluid or abscess fluid as needed. Drainage can diagnose and control the source at the same time.", "diagnostico/puncion-lumbar-y-analisis-del-lcr"),
    ("Secuenciación y metagenómica", "Sequencing and metagenomics", "Ayudan en casos seleccionados y en la vigilancia de brotes y resistencias. La contaminación y la interpretación clínica limitan su rendimiento.", "Helpful in selected cases and in outbreak and resistance surveillance. Contamination and clinical interpretation limit their performance.", "diagnostico/secuenciacion-y-metagenomica"),
    ("Interpretar el resultado", "Interpreting the result", "Integrar la probabilidad previa, el tiempo de evolución y el tratamiento recibido, y distinguir infección, colonización, contaminación y enfermedad no infecciosa.", "Combine pre-test probability, symptom duration and previous treatment, and tell infection, colonisation, contamination and non-infectious disease apart.", "preguntas-frecuentes/pcr-positiva-sin-sintomas"),
]
THER = [
    ("Antibacterianos", "Antibacterials", "Elección empírica o dirigida, espectro, farmacocinética y ajuste según el antibiograma y el foco.", "Empirical or targeted choice, spectrum, pharmacokinetics and adjustment to susceptibility and site.", "tratamientos/como-se-elige-un-antibiotico"),
    ("Antivirales y antirretrovirales", "Antivirals and antiretrovirals", "Indicaciones según el virus, el tiempo de evolución, las resistencias y las interacciones.", "Indications by virus, timing, resistance and interactions.", "farmacos/antirretrovirales"),
    ("Antifúngicos", "Antifungals", "La especie, la localización, la sensibilidad y el estado inmunitario orientan la estrategia.", "Species, site, susceptibility and immune status guide the strategy.", "farmacos/antifungicos"),
    ("Antiparasitarios", "Antiparasitics", "El agente, la fase del ciclo y la afectación de los órganos condicionan el tratamiento.", "The organism, life-cycle stage and organ involvement determine treatment.", "farmacos/antiparasitarios"),
    ("Control del foco", "Source control", "Drenaje, desbridamiento o retirada del material infectado cuando están indicados, junto con el tratamiento médico.", "Drainage, debridement or removal of infected material when indicated, alongside medical treatment.", "tratamientos/control-del-foco"),
    ("Uso prudente y resistencias", "Stewardship and resistance", "Reevaluar, desescalar e individualizar la duración. No tratar de forma automática una colonización ni un resultado positivo.", "Reassess, de-escalate and individualise duration. Do not automatically treat colonisation or a positive result.", "tratamientos/uso-prudente-de-antibioticos"),
]
PREV = [
    ("Vacunas e inmunización", "Vaccines and immunisation", "Calendario a lo largo de la vida, grupos de riesgo y vacunas antes de viajar.", "Lifelong schedules, risk groups and pre-travel vaccines.", "prevencion/calendario-de-vacunacion"),
    ("Transmisión y aislamiento", "Transmission and isolation", "Precauciones estándar y medidas de contacto, gotas o aérea según el agente y el contexto.", "Standard precautions and contact, droplet or airborne measures according to organism and setting.", "prevencion/mascarillas-ventilacion-y-aislamiento"),
    ("Salud sexual", "Sexual health", "Cribado adaptado, preservativo, vacunas y acceso a PrEP o PEP cuando corresponde.", "Tailored screening, condoms, vaccines and access to PrEP or PEP when appropriate.", "prevencion/salud-sexual-y-prevencion-de-its"),
    ("Agua, alimentos y vectores", "Water, food and vectors", "Seguridad alimentaria, saneamiento y protección frente a mosquitos y garrapatas.", "Food safety, sanitation and protection against mosquitoes and ticks.", "prevencion/seguridad-alimentaria-en-casa"),
    ("Higiene de manos", "Hand hygiene", "La medida más sencilla y eficaz para cortar la transmisión en casa y en el hospital.", "The simplest and most effective way to stop transmission at home and in hospital.", "prevencion/higiene-de-manos"),
    ("Microbiota y One Health", "Microbiota and One Health", "La relación entre microbios, personas, animales y ambiente. Asociación no es causalidad ni justifica cualquier probiótico.", "Links between microbes, people, animals and the environment. Association is not causation and does not justify every probiotic.", "el-mundo-microbiano/one-health"),
]
CLIN_DESC = {
    "COVID-19": ("De la infección aguda a la condición pos-COVID.", "From acute infection to post-COVID condition."),
    "VIH y sida": ("Diagnóstico, tratamiento antirretroviral, prevención e infecciones oportunistas.", "Diagnosis, antiretroviral therapy, prevention and opportunistic infections."),
    "Respiratorias": ("Neumonía, gripe, tuberculosis e infecciones de vías altas.", "Pneumonia, flu, tuberculosis and upper airway infections."),
    "Sistema nervioso": ("Meningitis, encefalitis y absceso cerebral.", "Meningitis, encephalitis and brain abscess."),
    "Sangre y corazón": ("Sepsis, bacteriemia, endocarditis e infección de catéteres.", "Sepsis, bloodstream infection, endocarditis and catheter infection."),
    "Digestivo e hígado": ("Diarrea, intoxicaciones alimentarias, hepatitis e infección abdominal.", "Diarrhoea, food poisoning, hepatitis and abdominal infection."),
    "Urinarias y de transmisión sexual": ("Infecciones urinarias, ITS y diagnóstico por localización.", "Urinary infections, STIs and site-specific diagnosis."),
    "Piel, hueso y articulaciones": ("Celulitis, infección necrosante, pie diabético, osteomielitis y prótesis.", "Cellulitis, necrotising infection, diabetic foot, osteomyelitis and prostheses."),
    "Ojo y boca": ("Infecciones oculares y odontógenas.", "Eye and dental infections."),
    "Situaciones especiales": ("Embarazo, recién nacidos, niños, inmunodepresión, viajes, zoonosis, hospital y resistencias.", "Pregnancy, newborns, children, immunosuppression, travel, zoonoses, hospitals and resistance."),
}
DRUG_ROWS = [
    ("Betalactámicos", "Beta-lactams", "amoxicilina · amoxicilina-clavulánico · cloxacilina · piperacilina-tazobactam · cefuroxima · ceftriaxona · cefepima · meropenem", "amoxicillin · co-amoxiclav · flucloxacillin · piperacillin-tazobactam · cefuroxime · ceftriaxone · cefepime · meropenem", ["farmacos/penicilinas", "farmacos/cefalosporinas", "farmacos/carbapenemicos-y-nuevos-betalactamicos"]),
    ("Macrólidos, tetraciclinas y otros", "Macrolides, tetracyclines and others", "azitromicina · claritromicina · doxiciclina · cotrimoxazol · clindamicina", "azithromycin · clarithromycin · doxycycline · co-trimoxazole · clindamycin", ["farmacos/macrolidos", "farmacos/tetraciclinas-y-cotrimoxazol"]),
    ("Quinolonas y aminoglucósidos", "Fluoroquinolones and aminoglycosides", "ciprofloxacino · levofloxacino · moxifloxacino · gentamicina · amikacina", "ciprofloxacin · levofloxacin · moxifloxacin · gentamicin · amikacin", ["farmacos/quinolonas", "farmacos/aminoglucosidos"]),
    ("Frente a grampositivos resistentes", "For resistant Gram-positives", "vancomicina · teicoplanina · daptomicina · linezolid · dalbavancina", "vancomycin · teicoplanin · daptomycin · linezolid · dalbavancin", ["farmacos/glucopeptidos-y-antibioticos-frente-a-grampositivos"]),
    ("Urinarios y anaerobios", "Urinary and anti-anaerobic", "fosfomicina · nitrofurantoína · pivmecilinam · metronidazol · fidaxomicina", "fosfomycin · nitrofurantoin · pivmecillinam · metronidazole · fidaxomicin", ["farmacos/antibioticos-urinarios", "farmacos/metronidazol-y-antibioticos-frente-a-anaerobios"]),
    ("Último recurso", "Last resort", "colistina · ceftazidima-avibactam · cefiderocol · meropenem-vaborbactam", "colistin · ceftazidime-avibactam · cefiderocol · meropenem-vaborbactam", ["farmacos/polimixinas-colistina", "farmacos/carbapenemicos-y-nuevos-betalactamicos"]),
    ("Antituberculosos", "Anti-tuberculosis", "isoniazida · rifampicina · pirazinamida · etambutol · bedaquilina · pretomanid", "isoniazid · rifampicin · pyrazinamide · ethambutol · bedaquiline · pretomanid", ["farmacos/antituberculosos"]),
    ("Antivirales", "Antivirals", "bictegravir · dolutegravir · tenofovir · lenacapavir · oseltamivir · nirmatrelvir-ritonavir · remdesivir · aciclovir · valganciclovir · entecavir · sofosbuvir-velpatasvir", "bictegravir · dolutegravir · tenofovir · lenacapavir · oseltamivir · nirmatrelvir-ritonavir · remdesivir · aciclovir · valganciclovir · entecavir · sofosbuvir-velpatasvir", ["farmacos/antirretrovirales", "farmacos/antivirales-de-la-gripe-y-la-covid", "farmacos/antiherpeticos", "farmacos/antivirales-de-las-hepatitis"]),
    ("Antifúngicos", "Antifungals", "fluconazol · voriconazol · isavuconazol · posaconazol · caspofungina · anidulafungina · rezafungina · anfotericina B liposomal", "fluconazole · voriconazole · isavuconazole · posaconazole · caspofungin · anidulafungin · rezafungin · liposomal amphotericin B", ["farmacos/antifungicos"]),
    ("Antiparasitarios y antipalúdicos", "Antiparasitics and antimalarials", "artemeter-lumefantrina · artesunato · atovacuona-proguanil · albendazol · ivermectina · praziquantel", "artemether-lumefantrine · artesunate · atovaquone-proguanil · albendazole · ivermectin · praziquantel", ["farmacos/antipaludicos", "farmacos/antiparasitarios"]),
]


def build(lang, g, allsec, search):
    T, page, write, md, prefix, SECTIONS, SRC, TODAY, MAIL, SITE = (g[k] for k in ("T", "page", "write", "md", "prefix", "SECTIONS", "SRC", "TODAY", "MAIL", "SITE"))
    fdate, has_img, isrc, credit, card_img = g["fdate"], g["has_img"], g["isrc"], g["credit"], g["card_img"]
    l = L[lang]
    t = T[lang]
    lp = "en/" if lang == "en" else ""
    if not os.path.exists(os.path.join(SRC, lang, "datos.py")):
        return build_lite(lang, g, search)
    data = runpy.run_path(os.path.join(SRC, lang, "datos.py"))

    # ---------- blog ----------
    posts = []
    bdir = os.path.join(SRC, lang, "blog")
    for fn in sorted(os.listdir(bdir), reverse=True):
        if fn.endswith(".md"):
            meta, body = g["read_md"](os.path.join(bdir, fn))
            meta["slug"] = fn[11:-3]
            meta["date"] = fn[:10]
            if lang == "en":
                body = re.sub(r"\]\(\.\./([a-z0-9-]+)/", lambda m: "](../" + g["PAIR"].get(f"blog/{m.group(1)}/", f"blog/{m.group(1)}/")[5:], g["to_en"](body))
            meta["body"] = body
            posts.append(meta)
    for p in posts:
        path = f"{lp}blog/{p['slug']}/"
        r = prefix(path)
        h = g["glos_link"](md(p["body"], lang), lang, r + lp).replace("@@R@@", r)
        hero = g["figure"](p["img"], p.get("img_alt", p["title"]), p.get("img_pie", ""), lang, "fig hero").replace("@@R@@", r) if p.get("img") else ""
        crumbs = f'<nav class="crumbs" aria-label="breadcrumb"><a href="../../">{t["home"]}</a> › <a href="../">Blog</a></nav>'
        others = "".join(f'<li><a href="../{o["slug"]}/">{esc(o["title"])}</a></li>' for o in posts if o is not p)
        out = f"""<header class="phead wrap">{crumbs}<span class="eyebrow">Blog · <time datetime="{p['date']}">{fdate(p['date'], lang)}</time></span><h1>{esc(p['title'])}</h1><p class="lead">{esc(p['desc'])}</p><p class="byline"><a href="../../{g['PROJECT'][lang][0][0]}/">{t['by']}</a></p></header>
<div class="wrap article"><article class="prose">{hero}{h}<p class="meta">{t['err']} <a href="mailto:{MAIL}">{MAIL}</a></p></article>
<aside class="aside"><div class="box"><h4>{t['posts']}</h4><ul>{others}</ul><p style="margin:10px 0 0"><a href="../">{t['allposts']} →</a></p></div></aside></div>"""
        write(path, page(lang, path, p["title"], p["desc"], out, ldtype="BlogPosting", og_type="article", og_img=p.get("img"),
                         extra_ld={"headline": p["title"], "datePublished": p["date"], "author": {"@type": "Person", "name": "Alejandro Rosàs"}}))
        search.append({"t": p["title"], "d": p["desc"], "u": path[len(lp):], "k": "Blog", "n": g["strip_tags"](h)[:400]})
    path = f"{lp}blog/"
    r = prefix(path)
    cards = "".join(f'<a class="card post" href="./{p["slug"]}/">{card_img(p.get("img"), r)}<span class="tag"><time datetime="{p["date"]}">{fdate(p["date"], lang)}</time></span><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="more">{t["read"]}</span></a>' for p in posts)
    write(path, page(lang, path, l["blog_title"], l["blog_desc"], f'<header class="phead wrap"><span class="eyebrow">Blog</span><h1>{l["blog_title"]}</h1><p class="lead">{l["blog_desc"]}</p><p><a href="./feed.xml">RSS</a></p></header><section class="wrap section" style="padding-top:0"><div class="grid">{cards}</div></section>', ldtype="Blog"))
    items = "".join(f"<item><title>{esc(p['title'])}</title><link>{SITE}{lp}blog/{p['slug']}/</link><guid>{SITE}{lp}blog/{p['slug']}/</guid><pubDate>{format_datetime(datetime.strptime(p['date'], '%Y-%m-%d').replace(hour=8, tzinfo=timezone.utc))}</pubDate><description>{esc(p['desc'])}</description></item>" for p in posts)
    write(f"{lp}blog/feed.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Microbiolopedia</title><link>{SITE}{lp}</link><description>{esc(l["blog_desc"])}</description><language>{lang}</language>{items}</channel></rss>\n')

    # ---------- historia ----------
    tl = data["HISTORIA"]
    path = f"{lp}{l['hist']}/"
    r = prefix(path)

    def _yr(y):
        m = re.search(r"\d{2,4}", y.replace(".", ""))
        n = int(m.group()) if m else 0
        return -n if "a. C." in y else n
    EN = lang == "en"
    if EN:
        tl = [tuple(g["to_en"](v) if isinstance(v, str) and i in (2, 3) else v for i, v in enumerate(x)) for x in tl]
    eras = [("all", "All"), ("e1", "Before 1900"), ("e2", "1900-1949"), ("e3", "1950-1999"), ("e4", "2000-today")] if EN else [("all", "Todo"), ("e1", "Antes de 1900"), ("e2", "1900-1949"), ("e3", "1950-1999"), ("e4", "2000-hoy")]

    def _era(y):
        n = _yr(y)
        return "e1" if n < 1900 else "e2" if n < 1950 else "e3" if n < 2000 else "e4"

    def _thumb(x):
        fn = x[4] if len(x) > 4 else None
        if not fn or not has_img(fn):
            return ""
        return (f'<figure class="tlimg"><img src="{isrc(fn, r)}" alt="{esc(x[1])}" loading="lazy" decoding="async"><figcaption>{credit(fn, lang)}</figcaption></figure>')
    lis = "".join(f'<li id="h{i}" data-era="{_era(x[0])}">{_thumb(x)}<span class="y">{esc(x[0])}</span><h3>{esc(x[1])}</h3><p class="sum">{x[2]}</p>' + (f'<details class="det"><summary>{"Read more" if EN else "Leer más"}</summary><p>{x[3]}</p></details>' if len(x) > 3 and x[3] else '') + '</li>' for i, x in enumerate(tl))
    dots = ""
    for i, x in enumerate(tl):
        n = _yr(x[0]); pos = 0 if n < 1800 else (n - 1800) / (2030 - 1800) * 100
        dots += f'<a class="tdot {_era(x[0])}" href="#h{i}" style="left:{pos:.1f}%" title="{esc(x[0])}: {esc(x[1])}"><span class="sr">{esc(x[0])}: {esc(x[1])}</span></a>'
    ticks = "".join(f'<span class="tick" style="left:{(y - 1800) / 230 * 100:.1f}%">{y}</span>' for y in (1800, 1850, 1900, 1950, 2000))
    chips = "".join(f'<button type="button" class="chip{" on" if k == "all" else ""}" data-era="{k}">{esc(v)}</button>' for k, v in eras)
    refs = "".join(f"<li>{x}</li>" for x in data["HISTORIA_FUENTES"])
    js = """<script>(function(){var c=document.querySelectorAll('.tlchips .chip'),li=document.querySelectorAll('ol.tl>li');c.forEach(function(b){b.addEventListener('click',function(){var e=b.getAttribute('data-era');c.forEach(function(x){x.classList.toggle('on',x===b)});li.forEach(function(l){l.style.display=(e==='all'||l.getAttribute('data-era')===e)?'':'none'})})});document.querySelectorAll('.tdot').forEach(function(d){d.addEventListener('click',function(){c[0].click();var t=document.querySelector(d.getAttribute('href'));if(t){var x=t.querySelector('details');if(x)x.open=true}})})})();</script>"""
    out = f"""<header class="phead wrap"><span class="eyebrow">{l['hist_e']}</span><h1>{l['hist_title']}</h1><p class="lead">{l['hist_desc']}</p></header>
<div class="wrap narrow"><div class="tlbar" aria-label="{"Visual timeline" if EN else "Cronología visual"}"><div class="track">{dots}</div><div class="ticks">{ticks}</div></div><p class="meta">{"Tap a dot to jump to a milestone, or filter by period." if EN else "Toca un punto para ir al hito, o filtra por época."}</p><div class="tlchips">{chips}</div></div>
<div class="wrap narrow prose"><ol class="tl">{lis}</ol><h2>{t['refs']}</h2><ol class="refs">{refs}</ol><p class="meta">{t['by']} · {t['upd']}: {fdate(TODAY, lang)}</p></div>{js}"""
    write(path, page(lang, path, l["hist_title"], l["hist_desc"], out, ldtype="Article", extra_ld={"headline": l["hist_title"]}))
    search.append({"t": l["hist_title"], "d": l["hist_desc"], "u": path[len(lp):], "k": l["hist_e"], "n": " ".join(x[1] for x in tl)})

    # ---------- glosario ----------
    gl = sorted(data["GLOSARIO"], key=lambda x: slugify(x[0]))
    path = f"{lp}{l['glos']}/"
    letters, blocks, cur = [], "", None
    gll = data.get("GLOS_LINKS", {})
    for term, d in gl:
        L0 = slugify(term)[0].upper()
        if L0 != cur:
            if cur:
                blocks += "</dl>"
            cur = L0
            letters.append(L0)
            blocks += f'<h2 id="{L0}">{L0}</h2><dl class="gl-list">'
        if term in gll:
            d = d + (f' <a href="{g["to_en"]("../" + gll[term])}">Read more</a>.' if EN else f' <a href="../{gll[term]}">Leer más</a>.')
        blocks += f'<dt id="{slugify(term)}">{esc(term)}</dt><dd>{d}</dd>'
        search.append({"t": term, "d": re.sub("<[^>]+>", "", d), "u": f"{l['glos']}/#{slugify(term)}", "k": "Glossary" if EN else "Glosario"})
    blocks += "</dl>"
    gdesc = l.get("glos_desc", "{n} términos").format(n=len(gl))
    nv = "".join(f'<a href="#{x}">{x}</a>' for x in letters)
    out = f"""<header class="phead wrap"><span class="eyebrow">{"Glossary" if EN else "Glosario"}</span><h1>{l['glos_title']}</h1><p class="lead">{gdesc}</p></header>
<div class="wrap narrow prose"><p class="glletras" style="display:flex;flex-wrap:wrap;gap:6px 12px;font-weight:600">{nv}</p>{blocks}<p class="meta">{t['by']} · {t['upd']}: {fdate(TODAY, lang)}</p></div>"""
    write(path, page(lang, path, l["glos_title"], gdesc, out, ldtype="DefinedTermSet"))
    search.append({"t": l["glos_title"], "d": gdesc, "u": path[len(lp):], "k": "", "n": ""})

    # ---------- quiz ----------
    qs = [dict(x) for x in data["QUIZ"]]
    temas = data["QUIZ_TEMAS"]
    path = f"{lp}quiz/"
    qdesc = (f"{len(qs)} questions with explanations. Play the daily 10-question quiz or choose a topic." if EN else f"{len(qs)} preguntas con explicación. Juega al quiz diario de 10 preguntas o elige un tema.")
    btns = f'<button class="on" data-m="diario">{l["q_daily"]}</button><button data-m="*">{l["q_all"]}</button>' + "".join(f'<button data-m="{k}">{esc(v)}</button>' for k, v in temas.items())
    out = f"""<header class="phead wrap"><span class="eyebrow">Quiz</span><h1>{l['quiz_title']}</h1><p class="lead">{qdesc}</p></header>
<div class="wrap narrow"><div class="filters" id="quiz-modes">{btns}</div>
<div class="quiz" id="bigquiz" data-all="{esc(json.dumps(qs, ensure_ascii=False))}"></div>{'<p class="note">This quiz is for learning only and does not replace medical advice. In an emergency, call 112 (Europe) or your local emergency number.</p>' if EN else ''}</div>"""
    write(path, page(lang, path, l["quiz_title"], qdesc, out, alt=("en/quiz/" if lang == "es" else "quiz/")))
    search.append({"t": l["quiz_title"], "d": qdesc, "u": path[len(lp):], "k": "Quiz", "n": ""})

    # ---------- proyecto ----------
    for slug, _ in g["PROJECT"][lang]:
        g["simple_page"](lang, slug, search)

    # ---------- fuentes ----------
    path = f"{lp}{l['fuentes']}/"
    groups = "".join(f'<h2>{esc(gname)}</h2><dl class="gl-list">' + "".join(f'<dt><a href="{u}" rel="noopener">{esc(nm)}</a> ↗</dt><dd>{esc(dd)}</dd>' for nm, u, dd in its) + "</dl>" for gname, its in data["FUENTES"])
    libros = "".join(f"<li>{b}</li>" for b in data["LIBROS"])
    out = f"""<header class="phead wrap"><span class="eyebrow">{t['refs']}</span><h1>{l['fuentes_title']}</h1><p class="lead">{l['fuentes_desc']}</p></header>
<div class="wrap narrow prose"><div class="note">{l['src_note']}</div>{groups}<h2>{l['libros_h']}</h2><p>{l['libros_p']}</p><ul>{libros}</ul><p class="meta">{t['upd']}: {fdate(TODAY, lang)}</p></div>"""
    write(path, page(lang, path, l["fuentes_title"], l["fuentes_desc"], out, ldtype="CollectionPage"))
    search.append({"t": l["fuentes_title"], "d": l["fuentes_desc"], "u": path[len(lp):], "k": t["refs"], "n": " ".join(nm for _, it in data["FUENTES"] for nm, _, _ in it)})

    # ---------- portada ----------
    if lang == "es":
        g["POSTS_ES"] = posts
        home(lang, g, allsec, posts, data)
    else:
        # Portada inglesa: misma estructura que la española, con las entradas del blog en inglés
        inv = {v: k for k, v in g["PAIR"].items()}
        eposts = [dict(p, slug=inv.get(f"blog/{p['slug']}/", f"blog/{p['slug']}/")[5:-1]) for p in posts]
        data_es = runpy.run_path(os.path.join(SRC, "es", "datos.py"))
        home("es", g, g["ALLSEC_ES"], eposts, data_es, mirror=True, en_posts=True)

    # ---------- 404 ----------
    if lang == "es":
        out = f'<header class="phead wrap"><span class="eyebrow">404</span><h1>{l["p404"]}</h1><p class="lead">{l["p404d"]}</p><p><a class="btn primary" href="/">{l["back"]}</a></p></header>'
        h = page(lang, "404.html", l["p404"], l["p404d"], out)
        h = h.replace('href="./', 'href="/').replace('src="./', 'src="/')
        write("404.html", h)


def mosaic(lang, g, allsec, r, lp, ui=None, lb="./"):
    """Mosaico de la portada: 3 fotos fijas y un repertorio que rota (app.js)."""
    l = L[ui or lang]
    ktxt = {s[1]: st[1] for s, st in zip(g["SECTIONS"][lang], g["SECTIONS"][ui or lang])}
    has_img, credit, IMG = g["has_img"], g["credit"], g["IMG"]
    pool = []
    for s in g["SECTIONS"][lang]:
        for it in allsec.get(s[0], []):
            k = it.get("img")
            if has_img(k) and IMG.get(k, {}).get("w") and IMG[k].get("file", "").lower().endswith((".jpg", ".jpeg")):
                c = IMG[k]
                pool.append({"i": f"{r}assets/img/{k}.jpg", "a": round(c["w"] / c["h"], 2), "t": it["title"], "k": s[1], "u": f"{lb}{s[0]}/{it['slug']}/", "c": credit(k, ui or lang, plain=True)})
    first = [x for x in pool if x["k"] == g["SECTIONS"][lang][0][1] and x["a"] >= 1.2][:1] + [x for x in pool if x["k"] == g["SECTIONS"][lang][6][1]][:1]
    for x in pool:
        x["k"] = ktxt.get(x["k"], x["k"])
    pg = IMG.get("portada-fleming", {}).get("page", "https://commons.wikimedia.org/")
    slots = f'<a class="visual" href="{lb}{l.get("photo_link", "")}"><img src="{r}assets/img/portada-fleming.jpg" alt="{esc(l["photo_alt"])}" width="960" height="1363" decoding="async" fetchpriority="high" style="object-position:center 40%"><span><small>{l.get("photo_badge", "")}</small>{esc(l["photo_t"])}</span></a>'
    pool, first = [], []  # Una sola imagen en la portada, como en Cardiolopedia
    for x in first:
        slots += f'<a class="visual" href="{x["u"]}"><img src="{x["i"]}" alt="{esc(x["t"])}" title="{esc(x["c"])}" decoding="async"><span><small>{esc(x["k"])}</small>{esc(x["t"])}<em class="vc">{esc(x["c"])}</em></span></a>'
    return (f'<div class="mosaic"><div class="heroimgs{" solo" if not pool else ""}" data-pool="{esc(json.dumps(pool, ensure_ascii=False))}">{slots}</div>'
            f'<p class="hcred">{l["photo_c"].replace("@@PAGE@@", pg)}</p><button type="button" class="mpause" aria-pressed="false" data-pause="{l.get("pause", "Pause photos")}" data-play="{l.get("play", "Resume photos")}" hidden>{l.get("pause", "Pause photos")}</button></div>')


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
    corecards = "".join(f'<a class="card big" href="{base}{s[0]}/">{card_img(s[4], r)}<span class="tag">{esc(st[1])}</span><h3>{esc(st[2])}</h3><p>{esc(st[3])}</p><span class="more">{n(s[0])} {W.get("fichas", "fichas")} →</span></a>' for s, st in zip(secs[1:4], stx[1:4]))
    doors = "".join(f'<div class="door"><span class="tag">{a}</span><h3><a href="{base}{u0}">{b}</a></h3><ul>' + "".join(f'<li><a href="{base}{u}">{nm}</a></li>' for u, nm in links) + "</ul></div>" for a, b, u0, links in l["doors"])
    feat = [(s, st) for s, st in zip(secs[3:], stx[3:]) if allsec.get(s[0])]
    featcards = "".join(f'<a class="card" href="{base}{s[0]}/">{card_img(s[4], r)}<span class="tag">{esc(st[1])}</span><h3>{esc(st[2])}</h3><p>{esc(st[3])}</p><span class="more">{n(s[0])} {W.get("art", "artículos")} →</span></a>' for s, st in feat[:6])
    tchips = "".join(f'<a class="tchip" href="{base}{s[0]}/">{esc(st[1])} <small>{n(s[0])}</small></a>' for s, st in feat[1:]) + "".join(f'<a class="tchip" href="{base}{u}/">{esc(nm)}</a>' for u, nm in W.get("chips", [("historia", "Historia"), ("glosario", "Glosario"), ("fuentes", "Fuentes")]))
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

<section class="section wrap" id="nucleo">
  <div class="shead"><div><span class="eyebrow">{l['core_e']}</span><h2>{l['core_h']}</h2></div><p>{l['core_p']}</p></div>
  <div class="grid feat">{corecards}</div>
  <div class="tchips"><span>{W.get("more", "Más temas:")}</span>{tchips}</div>
</section>

{hubs_block(l, allsec, base, es)}

<section class="wrap section"><div class="split2">
  <div class="dark2"><h2>{l['res_h']}</h2><p>{l['res_p']}</p><a class="btn" href="{base}{l['res_link']}">{l['res_btn']}</a></div>
  <div class="fam"><span class="eyebrow">{l['fam_e']}</span><h2>{l['fam_h']}</h2><p>{l['fam_p']}</p><a class="btn primary" href="{base}{l['fam_link']}">{l['fam_btn']}</a></div>
</div></section>

<section class="section wrap">
  <div class="shead"><div><span class="eyebrow">{l['blog_e']}</span><h2>{l['blog_h']}</h2></div><a class="btn" href="{base}blog/">{l['blog_btn']}</a></div>
  <div class="grid">{pcards}</div>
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
            if en and (en.split("/")[0] in avail_en or en == "topics/"):
                return f'href="./{en}"'
            return f'href="../{es_path}" hreflang="es"'
        body = re.sub(r'href="\.\./([a-z0-9][a-z0-9/-]*/)"', _map, body)
    title = l.get("title", "Microbiolopedia · Enciclopedia de microbiología humana y enfermedades infecciosas")
    write(lp, page(ui, lp, title, t["desc"], body, full_title=True, og_img="portada-fleming"))



def build_lite(lang, g, search):
    """Edición inglesa inicial: portada y páginas del proyecto; el resto enlaza a la versión en castellano."""
    T, page, write = g["T"], g["page"], g["write"]
    l = L[lang]
    t = T[lang]
    for slug, _ in g["PROJECT"][lang]:
        if os.path.exists(os.path.join(g["SRC"], lang, "pages", slug + ".md")):
            g["simple_page"](lang, slug, search)
    qf = os.path.join(g["SRC"], lang, "quiz.py")
    if os.path.exists(qf):
        qd = runpy.run_path(qf)
        qs, temas, path = [dict(x) for x in qd["QUIZ"]], qd["QUIZ_TEMAS"], f"{lang}/quiz/"
        qdesc = f"{len(qs)} questions with explanations. Play the daily 10-question quiz or choose a topic."
        btns = '<button class="on" data-m="diario">Daily quiz</button><button data-m="*">All</button>' + "".join(f'<button data-m="{k}">{esc(v)}</button>' for k, v in temas.items())
        out = f"""<header class="phead wrap"><span class="eyebrow">Quiz</span><h1>How much do you know about microbes and infections?</h1><p class="lead">{qdesc}</p></header>
<div class="wrap narrow"><div class="filters" id="quiz-modes">{btns}</div>
<div class="quiz" id="bigquiz" data-all="{esc(json.dumps(qs, ensure_ascii=False))}"></div><p class="note">This quiz is for learning only and does not replace medical advice. In an emergency, call 112 (Europe) or your local emergency number.</p></div>"""
        write(path, page(lang, path, "How much do you know about microbes and infections?", qdesc, out, alt="quiz/"))
        search.append({"t": "Microbes and infections quiz", "d": qdesc, "u": "quiz/", "k": "Quiz", "n": ""})
    if g.get("ALLSEC_ES") and os.path.exists(os.path.join(g["SRC"], "es", "datos.py")):
        data = runpy.run_path(os.path.join(g["SRC"], "es", "datos.py"))
        posts = g.get("POSTS_ES") or []
        home("es", g, g["ALLSEC_ES"], posts, data, mirror=True)
        return
    es_secs = g["SECTIONS"]["es"]
    card_img = g["card_img"]
    cards = "".join(f'<a class="card" href="../{es[0]}/" hreflang="es">{card_img(es[4], "../")}<span class="tag">{esc(en[1])}</span><h3>{esc(en[2])}</h3><p>{esc(en[3])}</p><span class="more">Read in Spanish →</span></a>' for es, en in zip(es_secs, g["SECTIONS"][lang]))
    body = f"""<section class="wrap hero">
  <div>
    <span class="eyebrow">{l['eyebrow']}</span>
    <h1>{l['h1']}</h1>
    <p class="lead">{l['lead']}</p>
    <div class="note" style="margin:18px 0 0">The English edition is on its way. Every section is already available in Spanish.</div>
    <div class="actions"><a class="btn primary" href="../" hreflang="es">Visit the Spanish edition →</a></div>
    <p class="hnote">{l['note']}</p>
  </div>
  <figure class="arch"><img src="../assets/img/portada-fleming.jpg" alt="{l['photo_alt']}" width="960" height="1363" decoding="async" fetchpriority="high" style="object-position:center 30%"><figcaption><b>{l['photo_t']}</b>{l['photo_c']}</figcaption></figure>
</section>
<section class="section wrap">
  <div class="shead"><div><span class="eyebrow">{l['map_e']}</span><h2>{l['map_h']}</h2></div><p>{l['map_p']}</p></div>
  <div class="grid feat">{cards}</div>
</section>
<section class="wrap" style="margin-bottom:22px"><div class="door" style="background:var(--soft2);display:grid;grid-template-columns:auto 1fr auto;gap:22px;align-items:center" id="autor">
  <span class="sym" style="width:64px;height:64px;border:1.5px solid var(--accent2);border-radius:50%;display:grid;place-items:center;font:30px var(--serif);color:var(--accent2)">AR</span>
  <div><span class="tag">{l['who_t']}</span><h3 style="margin:6px 0">{l['who_h']}</h3><p style="margin:0;color:var(--mute)">{l['who_p']}</p></div>
  <a class="btn" href="./about/">{l['who_btn']}</a>
</div></section>"""
    write("en/", page(lang, "en/", "Microbiolopedia · An encyclopedia of human microbiology and infectious diseases", t["desc"], body, full_title=True, og_img="portada-fleming"))
