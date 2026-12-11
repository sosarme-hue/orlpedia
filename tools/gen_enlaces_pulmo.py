"""Genera src/enlaces.py para Pulmonopedia: Medicapedia (enf/ y f/) y Farmacos.ai. Uso: python3 tools/gen_enlaces_pulmo.py links"""
import json, os, re, subprocess, sys, pprint
S = sys.argv[1]
enf = set(open(f"{S}/enf.txt").read().split()); fset = set(open(f"{S}/f.txt").read().split())
FA = dict(zip(open(f"{S}/fa_es.txt").read().split(), open(f"{S}/fa_en.txt").read().split()))
E = {
 "asma": ["asma"], "asma-grave": ["asma", "asma-inducido-por-aspirina"], "asma-infantil": ["asma", "bronquiolitis"],
 "rinitis-alergica-y-asma": ["rinitis-alergica", "rinitis"], "epoc": ["enfermedad-pulmonar-obstructiva-cronica"],
 "exacerbaciones-de-la-epoc": ["enfermedad-pulmonar-obstructiva-cronica", "insuficiencia-respiratoria"],
 "enfisema-y-deficit-de-alfa-1-antitripsina": ["enfisema-pulmonar", "enfisema", "deficiencia-de-alfa-1-antitripsina"],
 "bronquiectasias": ["bronquiectasia"], "fibrosis-quistica": ["fibrosis-quistica"],
 "bronquiolitis-obliterante-y-enfermedad-de-pequena-via": ["bronquiolitis-obliterante", "panbronquiolitis-difusa"],
 "neumonia-adquirida-en-la-comunidad": ["neumonia", "infeccion-neumococal", "bronconeumonia"],
 "neumonia-nosocomial-y-asociada-a-ventilacion": ["neumonia"], "neumonia-por-aspiracion-y-disfagia": ["neumonia-por-aspiracion"],
 "gripe": ["gripe", "gripe-aviaria", "gripe-porcina"], "covid-19-y-covid-persistente": ["covid-19", "covid-persistente"],
 "virus-respiratorio-sincitial-y-bronquiolitis": ["bronquiolitis", "neumonia-viral"], "tos-ferina": ["tos-ferina"],
 "bronquitis-aguda-y-resfriado": ["bronquitis", "laringotraqueobronquitis", "traqueitis"],
 "tuberculosis": ["tuberculosis", "tuberculosis-pulmonar", "tuberculosis-farmaco-resistente", "tuberculosis-miliar"],
 "aspergilosis-y-micosis-pulmonares": ["aspergilosis", "aspergiloma", "aspergilosis-broncopulmonar-alergica", "neumonia-fungica"],
 "absceso-pulmonar-y-empiema": ["absceso-pulmonar", "empiema-pleural"],
 "enfermedades-pulmonares-intersticiales": ["enfermedad-pulmonar-intersticial", "neumonia-intersticial-idiopatica"],
 "fibrosis-pulmonar-idiopatica": ["fibrosis-pulmonar-idiopatica", "fibrosis-pulmonar"], "sarcoidosis": ["sarcoidosis"],
 "neumonitis-por-hipersensibilidad": ["alveolitis-alergica-extrinseca", "enfermedad-del-pulmon-del-granjero"],
 "pulmon-y-enfermedades-autoinmunes": ["lupus-eritematoso", "granulomatosis-con-poliangitis"],
 "enfermedades-pulmonares-eosinofilas": ["neumonia-eosinofilica", "aspergilosis-broncopulmonar-alergica"],
 "enfermedades-pulmonares-raras": ["linfangioleiomiomatosis", "proteinosis-alveolar-pulmonar", "histiocitosis-de-celulas-de-langerhans"],
 "cancer-de-pulmon": ["cancer-de-pulmon", "carcinoma-pulmonar-no-microcitico", "adenocarcinoma-pulmonar"],
 "cancer-de-pulmon-microcitico": ["cancer-de-pulmon-de-celulas-pequenas"], "nodulo-pulmonar": ["nodulo-pulmonar-solitario"],
 "mesotelioma-pleural": ["mesotelioma"], "tromboembolismo-pulmonar": ["trombosis-pulmonar"],
 "hipertension-pulmonar": ["hipertension-pulmonar", "cor-pulmonale"], "hipertension-pulmonar-tromboembolica-cronica": ["hipertension-pulmonar"],
 "derrame-pleural": ["pleuritis", "empiema-pleural"], "neumotorax": ["neumotorax", "neumomediastino"],
 "apnea-obstructiva-del-sueno": ["apnea-obstructiva-del-sueno", "apnea-del-sueno"], "insuficiencia-respiratoria": ["insuficiencia-respiratoria"],
 "sindrome-de-distres-respiratorio-agudo": ["sindrome-de-distres-respiratorio"], "silicosis": ["silicosis"],
 "enfermedades-por-amianto": ["asbestosis", "mesotelioma"], "asma-ocupacional-y-otras-neumopatias-laborales": ["neumoconiosis", "aluminosis-del-pulmon"],
 "lesiones-por-inhalacion-y-vapeo": ["lesion-pulmonar-asociada-al-uso-de-cigarrillos-electronicos-o-al-vapeo"],
 "mal-de-altura": ["edema-pulmonar-de-altitud"], "displasia-broncopulmonar": ["displasia-broncopulmonar"],
 "respiracion-disfuncional-y-obstruccion-laringea-inducible": ["laringoespasmo"],
 "traqueobroncomalacia-y-estenosis-traqueal": ["traqueomalacia", "laringomalacia"], "rinosinusitis-cronica-y-poliposis-nasal": ["sinusitis"],
 "legionella-y-neumonias-atipicas": ["legionelosis"], "infecciones-pulmonares-en-inmunodeprimidos": ["neumocistosis", "neumonia-fungica"],
 "micosis-endemicas": ["histoplasmosis"], "neumonia-organizada-y-otras-neumonias-intersticiales": ["neumonia-organizada-criptogenica", "neumonia-intersticial-aguda"],
 "vasculitis-pulmonares-y-hemorragia-alveolar": ["granulomatosis-con-poliangitis"], "neumoconiosis-del-carbon-beriliosis-y-otras": ["neumoconiosis-de-los-mineros-del-carbon", "neumoconiosis"],
 "malformaciones-pulmonares-congenitas-y-problemas-del-recien-nacido": ["malformacion-congenita-de-las-vias-respiratorias-pulmonares", "secuestro-broncopulmonar"],
}
F = {
 "farmacos/broncodilatadores-de-accion-corta": "salbutamol terbutalina ipratropio",
 "farmacos/agonistas-beta2-de-accion-larga": "formoterol indacaterol",
 "farmacos/antimuscarinicos-de-accion-larga": "tiotropio aclidinio",
 "farmacos/corticoides-inhalados": "budesonida beclometasona fluticasona mometasona",
 "farmacos/terapia-doble-y-triple-inhalada": "budesonida formoterol beclometasona fluticasona tiotropio indacaterol",
 "farmacos/biologicos-del-asma": "omalizumab mepolizumab benralizumab dupilumab",
 "farmacos/biologicos-en-la-epoc": "dupilumab mepolizumab",
 "farmacos/montelukast-y-antileucotrienos": "montelukast",
 "farmacos/roflumilast-teofilina-y-ensifentrina": "roflumilast teofilina",
 "farmacos/corticoides-orales-y-sistemicos": "prednisona prednisolona metilprednisolona",
 "farmacos/antibioticos-respiratorios": "amoxicilina amoxicilina-acido-clavulanico azitromicina claritromicina levofloxacino moxifloxacino cefditoreno cefuroxima ceftriaxona doxiciclina linezolid cotrimoxazol",
 "farmacos/antituberculosos": "isoniazida rifampicina pirazinamida etambutol bedaquilina estreptomicina",
 "farmacos/antivirales-y-anticuerpos-respiratorios": "oseltamivir nirmatrelvir-ritonavir",
 "farmacos/antifibroticos": "nintedanib pirfenidona",
 "farmacos/farmacos-de-la-hipertension-pulmonar": "bosentan sildenafilo tadalafilo",
 "farmacos/anticoagulantes-en-la-embolia-pulmonar": "apixaban rivaroxaban dabigatran enoxaparina heparina-sodica heparina fondaparinux",
 "farmacos/farmacos-para-dejar-de-fumar": "vareniclina bupropion nicotina",
 "farmacos/mucoliticos-y-antitusivos": "acetilcisteina carbocisteina codeina dextrometorfano",
 "farmacos/farmacos-que-afectan-al-pulmon": "amiodarona metotrexato nitrofurantoina bleomicina",
 "enfermedades/asma": "salbutamol budesonida formoterol montelukast", "enfermedades/asma-grave": "omalizumab mepolizumab benralizumab dupilumab",
 "enfermedades/epoc": "tiotropio aclidinio indacaterol formoterol roflumilast", "enfermedades/exacerbaciones-de-la-epoc": "prednisona amoxicilina-acido-clavulanico salbutamol",
 "enfermedades/neumonia-adquirida-en-la-comunidad": "amoxicilina levofloxacino azitromicina ceftriaxona",
 "enfermedades/gripe": "oseltamivir", "enfermedades/covid-19-y-covid-persistente": "nirmatrelvir-ritonavir",
 "enfermedades/tuberculosis": "isoniazida rifampicina pirazinamida etambutol",
 "enfermedades/fibrosis-pulmonar-idiopatica": "nintedanib pirfenidona", "enfermedades/hipertension-pulmonar": "sildenafilo tadalafilo bosentan",
 "enfermedades/tromboembolismo-pulmonar": "apixaban rivaroxaban enoxaparina", "enfermedades/rinitis-alergica-y-asma": "mometasona bilastina cetirizina",
 "enfermedades/tos-ferina": "azitromicina claritromicina", "enfermedades/bronquiectasias": "azitromicina", "enfermedades/sarcoidosis": "prednisona metotrexato",
 "tratamientos/tratamiento-del-tabaquismo": "vareniclina bupropion nicotina",
}
def cache(name):
    p = f"{S}/{name}"; return p, (json.load(open(p)) if os.path.exists(p) else {})
HP, h1 = cache("h1_pulmo.json")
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
                 ("Dabigatran", "Dabigatrán"), ("Bupropion", "Bupropión"), ("Amoxicillin clavulanate", "Co-amoxiclav"), ("Co trimoxazole", "Co-trimoxazole"), ("Heparin sodium", "Heparin sodium")]:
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
    o.write("# Generado por tools/gen_enlaces_pulmo.py. Medicapedia: historia de enfermedades y fármacos. Farmacos.ai: fichas de medicamentos.\n")
    for n in ["MEDICA", "MEDICA_T", "MEDICA_EN", "MEDICA_F", "MEDICA_FT", "FARMA", "DRUG", "DRUG_EN", "DRUG_EN_T"]:
        o.write(f"{n} = " + pprint.pformat(globals()[n], width=160) + "\n")
print(len(MEDICA), "enf;", len(MEDICA_F), "f;", len(FARMA), "farma;", len(DRUG), "drugs; no en farmacos.ai:", miss)
print("enf sin medicapedia:", [k for k in E if "enfermedades/" + k not in MEDICA])
