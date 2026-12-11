"""Genera src/enlaces.py para Uronephropedia: Medicapedia (enf/ y f/) y Farmacos.ai. Uso: python3 tools/gen_enlaces_uro.py links"""
import json, os, re, subprocess, sys, pprint
S = sys.argv[1]
enf = set(open(f"{S}/enf.txt").read().split()); fset = set(open(f"{S}/f.txt").read().split())
FA = dict(zip(open(f"{S}/fa_es.txt").read().split(), open(f"{S}/fa_en.txt").read().split()))
E = {
 "enfermedad-renal-cronica": ["enfermedad-renal-cronica", "insuficiencia-renal"], "enfermedad-renal-diabetica": ["nefropatia-diabetica"],
 "hipertension-arterial-y-rinon": ["nefropatia-hipertensiva"], "alteraciones-del-metabolismo-oseo-mineral": ["hiperparatiroidismo-secundario"],
 "enfermedad-renal-cronica-avanzada-y-uremia": ["uremia", "insuficiencia-renal"], "nefropatia-por-acido-urico-y-gota": ["gota", "hiperuricemia"],
 "lesion-renal-aguda": ["insuficiencia-renal-aguda"], "nefrotoxicidad-por-farmacos-y-contraste": ["nefropatia-por-analgesicos", "fibrosis-sistemica-nefrogenica"],
 "rabdomiolisis-y-rinon": ["rabdomiolisis", "mioglobinuria"], "sindrome-hepatorrenal": ["sindrome-hepatorrenal"], "nefritis-tubulointersticial": ["nefritis", "nefropatia-por-analgesicos"],
 "sindrome-nefrotico": ["sindrome-nefrotico", "sindrome-nefrotico-congenito"], "sindrome-nefritico-y-glomerulonefritis-rapidamente-progresiva": ["sindrome-nefritico", "glomerulonefritis-rapidamente-progresiva", "glomerulonefritis"],
 "nefropatia-iga": ["nefropatia-por-iga"], "vasculitis-iga": ["purpura-de-schonlein-henoch"], "nefropatia-membranosa": ["glomerulonefritis-membranosa"],
 "glomeruloesclerosis-focal-y-segmentaria": ["glomeruloesclerosis-focal-y-segmentaria"], "nefritis-lupica": ["nefritis-lupica", "lupus-eritematoso"],
 "vasculitis-anca-y-rinon": ["vasculitis"], "enfermedad-anti-membrana-basal-glomerular": ["sindrome-de-goodpasture"],
 "glomerulopatia-c3-y-glomerulonefritis-membranoproliferativa": ["glomerulonefritis-membranoproliferativa"], "glomerulonefritis-postinfecciosa": ["glomerulonefritis-postestreptococica"],
 "sindrome-hemolitico-uremico-y-microangiopatias-tromboticas": ["sindrome-uremico-hemolitico"], "amiloidosis-renal-y-gammapatias-monoclonales": ["amiloidosis", "mieloma-multiple"],
 "poliquistosis-renal-autosomica-dominante": ["enfermedad-poliquistica-renal", "poliquistosis-renal"], "sindrome-de-alport": ["sindrome-de-alport"], "enfermedad-de-fabry": ["enfermedad-de-fabry"],
 "tubulopatias-hereditarias": ["sindrome-de-bartter", "sindrome-de-gitelman", "glucosuria-renal"], "hiperoxaluria-cistinuria-y-otras-enfermedades-metabolicas": ["hiperoxaluria", "cistinuria", "cistinosis"],
 "quistes-renales-simples-y-complejos": ["quiste-renal"], "enfermedades-renales-geneticas-raras": ["nefronoptisis", "espongiosis-medular-renal"],
 "hiponatremia": ["hiponatremia"], "hipernatremia-y-deshidratacion": ["deshidratacion"], "hipopotasemia": ["hipopotasemia"],
 "acidosis-y-alcalosis": ["acidosis-tubular-renal", "acidosis-metabolica", "alcalosis-metabolica"], "diabetes-insipida-nefrogenica-y-poliuria": ["diabetes-insipida-nefrogenica", "diabetes-insipida"],
 "edemas-y-retencion-de-liquidos": ["edema"], "hipertension-renovascular-y-estenosis-de-la-arteria-renal": ["estenosis-de-la-arteria-renal"],
 "trombosis-de-la-vena-renal-e-infarto-renal": ["trombosis-de-la-vena-renal"], "rinon-y-embarazo": ["preeclampsia"],
 "cistitis": ["cistitis", "infeccion-urinaria"], "infecciones-urinarias-recurrentes": ["infeccion-urinaria"], "pielonefritis": ["pielonefritis"], "bacteriuria-asintomatica": ["bacteriuria", "piuria"],
 "infeccion-urinaria-asociada-a-sonda": ["infeccion-urinaria"], "infeccion-urinaria-en-ninos-y-reflujo-vesicoureteral": ["reflujo-vesicoureteral"],
 "prostatitis-y-dolor-pelvico-cronico": ["prostatitis", "chronic-prostatitis-chronic-pelvic-pain-syndrome"], "epididimitis-y-orquitis": ["epididimitis", "orquitis"],
 "tuberculosis-urogenital-y-esquistosomiasis": ["esquistosomiasis"], "calculos-renales": ["calculo-renal", "litiasis-urinaria", "calculo-vesical", "nefrocalcinosis"], "colico-renal": ["calculo-renal"],
 "hidronefrosis-y-uropatia-obstructiva": ["hidronefrosis"], "estenosis-de-uretra-y-de-la-union-pieloureteral": ["estenosis-uretral"],
 "hiperplasia-benigna-de-prostata": ["hiperplasia-benigna-de-prostata"], "vejiga-hiperactiva": ["sindrome-de-vejiga-hiperactiva"], "incontinencia-urinaria-de-esfuerzo": ["incontinencia-urinaria"],
 "incontinencia-urinaria-en-personas-mayores": ["incontinencia-urinaria"], "cistitis-intersticial-sindrome-de-vejiga-dolorosa": ["cistitis-intersticial"], "vejiga-neurogena": ["vejiga-neurogenica"],
 "prolapso-de-organos-pelvicos": ["cistocele", "prolapso-uterino"], "enuresis-nocturna": ["enuresis-nocturna"], "proteinuria-y-orina-espumosa": ["proteinuria"],
 "cancer-de-prostata": ["cancer-de-prostata"], "cancer-de-prostata-avanzado": ["cancer-de-prostata"], "cancer-de-vejiga": ["cancer-de-vejiga"], "cancer-de-rinon": ["cancer-de-rinon", "carcinoma-renal"],
 "cancer-de-testiculo": ["cancer-de-testiculo", "seminoma"], "cancer-de-pene-y-de-uretra": ["cancer-de-pene", "cancer-uretral"], "tumores-suprarrenales-incidentales": ["adrenal-gland-neoplasm"],
 "disfuncion-erectil": ["disfuncion-erectil"], "enfermedad-de-peyronie": ["enfermedad-de-la-peyronie"], "infertilidad-masculina": ["infertilidad-masculina"],
 "varicocele-hidrocele-y-bultos-escrotales": ["varicocele", "hidrocele"], "torsion-testicular-y-escroto-agudo": ["torsion-testicular"], "fimosis-parafimosis-y-balanitis": ["fimosis", "parafimosis"],
 "priapismo": ["priapismo"], "criptorquidia": ["criptorquidia"], "hipospadias": ["hipospadias"],
 "malformaciones-congenitas-del-rinon-y-vias-urinarias": ["agenesia-renal", "rinon-en-herradura", "displasia-renal-multiquistica", "valvula-uretral-posterior", "ureterocele"],
 "enfermedad-renal-en-la-infancia": ["tumor-de-wilms", "sindrome-nefrotico-congenito"], "traumatismos-renales-y-urologicos": ["fractura-de-pene"], "anemia-de-la-enfermedad-renal-cronica": ["anemia"],
}
F = {
 "farmacos/estatinas-y-otros-hipolipemiantes-en-la-erc": "atorvastatina rosuvastatina simvastatina pravastatina ezetimiba",
 "farmacos/prevencion-no-antibiotica-de-la-infeccion-urinaria": "estriol",
 "farmacos/antihipertensivos-en-la-enfermedad-renal": "amlodipino diltiazem verapamilo bisoprolol carvedilol nebivolol atenolol metildopa espironolactona",
 "farmacos/antidiabeticos-en-la-enfermedad-renal": "metformina sitagliptina linagliptina insulina-glargina pioglitazona gliclazida",
 "farmacos/anticoagulantes-y-antiagregantes-en-la-enfermedad-renal": "apixaban rivaroxaban dabigatran acenocumarol warfarina enoxaparina clopidogrel acido-acetilsalicilico",
 "farmacos/analgesicos-del-colico-renal-y-del-dolor-urologico": "metamizol paracetamol ketorolaco dexketoprofeno diclofenaco ibuprofeno tramadol morfina",
 "farmacos/antibioticos-de-prostatitis-epididimitis-e-its": "ceftriaxona doxiciclina azitromicina levofloxacino ciprofloxacino metronidazol gentamicina",
 "farmacos/farmacos-de-la-vejiga-dolorosa": "amitriptilina hidroxizina",
 "farmacos/alprostadil-dapoxetina-y-otros-tratamientos-sexuales": "dapoxetina lidocaina tadalafilo",
 "farmacos/inhibidores-sglt2": "dapagliflozina empagliflozina canagliflozina", "farmacos/ieca-y-ara-ii": "enalapril ramipril losartan valsartan telmisartan perindopril",
 "farmacos/finerenona-y-antagonistas-mineralocorticoides": "finerenona espironolactona eplerenona", "farmacos/agonistas-glp-1-y-rinon": "semaglutida dulaglutida liraglutida tirzepatida",
 "farmacos/diureticos": "furosemida torasemida hidroclorotiazida indapamida espironolactona acido-etacrinico", "farmacos/quelantes-del-fosforo-y-calcimimeticos": "sevelamero cinacalcet calcitriol paricalcitol",
 "farmacos/quelantes-del-potasio": "", "farmacos/tratamientos-de-la-anemia-renal": "darbepoetina hierro-sacarosa", "farmacos/inmunosupresores-del-trasplante-renal": "ciclosporina azatioprina",
 "farmacos/farmacos-de-las-glomerulonefritis": "rituximab budesonida", "farmacos/antibioticos-de-la-infeccion-urinaria": "fosfomicina nitrofurantoina cefuroxima cefixima ciprofloxacino levofloxacino cotrimoxazol trimetoprima amoxicilina-acido-clavulanico cefalosporina",
 "farmacos/farmacos-para-la-litiasis": "tamsulosina alopurinol hidroclorotiazida", "farmacos/alfabloqueantes": "tamsulosina silodosina alfuzosina terazosina",
 "farmacos/inhibidores-de-la-5-alfa-reductasa": "finasterida dutasterida", "farmacos/antimuscarinicos-y-agonistas-beta-3": "solifenacina fesoterodina tolterodina oxibutinina mirabegron",
 "farmacos/desmopresina": "desmopresina", "farmacos/inhibidores-de-la-fosfodiesterasa-5": "sildenafilo tadalafilo vardenafilo avanafilo alprostadil", "farmacos/testosterona": "testosterona",
 "farmacos/tratamiento-hormonal-del-cancer-de-prostata": "leuprorelina abiraterona enzalutamida bicalutamida", "farmacos/inmunoterapia-y-terapias-dirigidas-en-cancer-urologico": "pembrolizumab",
 "farmacos/aine-y-farmacos-nefrotoxicos": "ibuprofeno naproxeno diclofenaco dexibuprofeno", "farmacos/ajuste-de-farmacos-en-la-enfermedad-renal": "metformina",
 "farmacos/bicarbonato-y-tratamiento-de-la-acidosis": "",
 "enfermedades/enfermedad-renal-cronica": "dapagliflozina empagliflozina enalapril losartan finerenona", "enfermedades/enfermedad-renal-diabetica": "dapagliflozina empagliflozina finerenona semaglutida losartan",
 "enfermedades/hipertension-arterial-y-rinon": "enalapril losartan amlodipino hidroclorotiazida indapamida", "enfermedades/alteraciones-del-metabolismo-oseo-mineral": "calcitriol paricalcitol cinacalcet sevelamero",
 "enfermedades/anemia-de-la-enfermedad-renal-cronica": "darbepoetina hierro-sacarosa", "enfermedades/nefropatia-por-acido-urico-y-gota": "alopurinol febuxostat colchicina",
 "enfermedades/edemas-y-retencion-de-liquidos": "furosemida torasemida espironolactona", "enfermedades/cistitis": "fosfomicina nitrofurantoina", "enfermedades/infecciones-urinarias-recurrentes": "fosfomicina nitrofurantoina trimetoprima",
 "enfermedades/pielonefritis": "cefuroxima cefixima ciprofloxacino amoxicilina-acido-clavulanico", "enfermedades/prostatitis-y-dolor-pelvico-cronico": "ciprofloxacino levofloxacino cotrimoxazol tamsulosina",
 "enfermedades/calculos-renales": "tamsulosina alopurinol hidroclorotiazida", "enfermedades/colico-renal": "diclofenaco tamsulosina", "enfermedades/hiperplasia-benigna-de-prostata": "tamsulosina silodosina alfuzosina finasterida dutasterida tadalafilo",
 "enfermedades/vejiga-hiperactiva": "solifenacina fesoterodina mirabegron oxibutinina", "enfermedades/nicturia": "desmopresina", "enfermedades/enuresis-nocturna": "desmopresina",
 "enfermedades/disfuncion-erectil": "sildenafilo tadalafilo vardenafilo avanafilo", "enfermedades/hipogonadismo-masculino": "testosterona",
 "enfermedades/cancer-de-prostata": "leuprorelina bicalutamida", "enfermedades/cancer-de-prostata-avanzado": "abiraterona enzalutamida leuprorelina", "enfermedades/nefritis-lupica": "rituximab",
 "enfermedades/vasculitis-anca-y-rinon": "rituximab", "enfermedades/nefropatia-iga": "budesonida", "enfermedades/complicaciones-del-trasplante-renal": "ciclosporina",
}
def cache(name):
    p = f"{S}/{name}"; return p, (json.load(open(p)) if os.path.exists(p) else {})
HP, h1 = cache("h1_uro.json")
def title(path):
    if path not in h1:
        out = subprocess.run(["curl", "-s", "-m", "20", f"https://medicapedia.org/{path}.html"], capture_output=True, text=True).stdout
        m = re.search(r"<h1[^>]*>(.*?)</h1>", out, re.S); t = re.sub(r"<[^>]+>|\s+", " ", m.group(1)).strip() if m else None
        h1[path] = None if (not t or "Does Not Exist" in t) else t
        json.dump(h1, open(HP, "w"), ensure_ascii=False)
    return h1[path]
def pretty(s):
    t = s.replace("-", " ").capitalize()
    for a, b in [("Amoxicilina acido clavulanico", "Amoxicilina/ácido clavulánico"), ("Nirmatrelvir ritonavir", "Nirmatrelvir/ritonavir"), ("Heparina sodica", "Heparina sódica"),
                 ("Acetilcisteina", "Acetilcisteína"), ("Carbocisteina", "Carbocisteína"), ("Codeina", "Codeína"), ("Bosentan", "Bosentán"), ("Apixaban", "Apixabán"), ("Rivaroxaban", "Rivaroxabán"),
                 ("Dabigatran", "Dabigatrán"), ("Bupropion", "Bupropión"), ("Sevelamero", "Sevelámero"), ("Losartan", "Losartán"), ("Valsartan", "Valsartán"), ("Telmisartan", "Telmisartán"), ("Finerenona", "Finerenona"), ("Fosfomicina", "Fosfomicina"), ("Nitrofurantoina", "Nitrofurantoína"), ("Mirabegron", "Mirabegrón"), ("Hierro sacarosa", "Hierro sacarosa"), ("Cotrimoxazol", "Cotrimoxazol"), ("Acido etacrinico", "Ácido etacrínico"), ("Amlodipino", "Amlodipino"), ("Amoxicillin clavulanate", "Co-amoxiclav"), ("Co trimoxazole", "Co-trimoxazole"), ("Heparin sodium", "Heparin sodium")]:
        t = t.replace(a, b)
    return t
MEDICA, MEDICA_T, MEDICA_EN, MEDICA_F, MEDICA_FT, FARMA, DRUG, DRUG_EN, DRUG_EN_T = {}, {}, {}, {}, {}, {}, {}, {}, {}
for k, v in E.items():
    ok = [s for s in v if s in enf and title("enf/" + s)]
    if ok: MEDICA["enfermedades/" + k] = ok
    for s in ok:
        MEDICA_T[s] = title("enf/" + s); t = title("en/enf/" + s)
        if t: MEDICA_EN[s] = t
for k, v in F.items():
    v = v.split()
    a = [s for s in v if s in fset and title("f/" + s)]
    if a and k.startswith("farmacos/"): MEDICA_F[k] = a
    for s in a: MEDICA_FT[s] = title("f/" + s)
    b = [s for s in v if s in FA]
    if b: FARMA[k] = b
    for s in b: DRUG[s] = pretty(s); DRUG_EN[s] = FA[s]; DRUG_EN_T[FA[s]] = pretty(FA[s])
miss = sorted({s for v in F.values() for s in v.split()} - set(FA))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "enlaces.py")
with open(out, "w") as o:
    o.write("# Generado por tools/gen_enlaces_uro.py. Medicapedia: historia de enfermedades y fármacos. Farmacos.ai: fichas de medicamentos.\n")
    for n in ["MEDICA", "MEDICA_T", "MEDICA_EN", "MEDICA_F", "MEDICA_FT", "FARMA", "DRUG", "DRUG_EN", "DRUG_EN_T"]:
        o.write(f"{n} = " + pprint.pformat(globals()[n], width=160) + "\n")
print(len(MEDICA), "enf;", len(MEDICA_F), "f;", len(FARMA), "farma;", len(DRUG), "drugs; no en farmacos.ai:", miss)
print("enf sin medicapedia:", [k for k in E if "enfermedades/" + k not in MEDICA])
