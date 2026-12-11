"""Genera src/enlaces.py para Gastroenteropedia: Medicapedia (enf/ y f/) y Farmacos.ai. Uso: python3 tools/gen_enlaces_gastro.py links"""
import json, os, re, subprocess, sys, pprint
S = sys.argv[1]
enf = set(open(f"{S}/enf.txt").read().split()); fset = set(open(f"{S}/f.txt").read().split())
FA = dict(zip(open(f"{S}/fa_es.txt").read().split(), open(f"{S}/fa_en.txt").read().split()))

G = [l.split("|") for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "CATALOGO.txt"), encoding="utf-8") if l[0] != "#" and "|" in l]
E = {f"enfermedades/{c[3]}": [c[3]] for c in G if c[0] == "enfermedades" and c[3] in enf}
E.update({
 "enfermedades/gastritis": ["gastritis", "gastritis-atrofica"], "enfermedades/pancreatitis-aguda": ["pancreatitis-aguda"], "enfermedades/pancreatitis-cronica": ["pancreatitis-cronica"],
 "enfermedades/calculos-biliares": ["colelitiasis", "colico-biliar"], "enfermedades/colecistitis-y-colangitis": ["colecistitis", "colangitis"],
 "enfermedades/hepatitis-viricas": ["hepatitis-viral", "hepatitis-a", "hepatitis-e"], "enfermedades/hepatitis-b-cronica": ["hepatitis-b"],
 "enfermedades/enfermedad-hepatica-metabolica-masld": ["enfermedad-del-higado-graso-no-alcoholico", "higado-graso"], "enfermedades/enfermedad-hepatica-por-alcohol": ["hepatopatia-alcoholica", "hepatitis-alcoholica"],
 "enfermedades/hemocromatosis-y-wilson": ["hemocromatosis", "enfermedad-de-wilson"], "enfermedades/cancer-de-higado": ["carcinoma-hepatocelular", "cancer-de-higado"],
 "enfermedades/fisura-anal-y-fistula": ["fisura-anal", "fistula-anal"], "enfermedades/sobrecrecimiento-bacteriano-sibo": ["sobrecrecimiento-bacteriano-del-intestino-delgado"],
 "enfermedades/infeccion-por-clostridioides-difficile": ["infeccion-por-clostridioides-difficile", "colitis-seudomembranosa"], "enfermedades/parasitos-intestinales": ["giardiasis", "amebiasis", "ascariasis"],
 "enfermedades/enfermedad-diverticular": ["diverticulitis", "diverticulosis"], "enfermedades/polipos-de-colon": ["polipo-de-colon", "adenoma-colorrectal"], "enfermedades/cancer-colorrectal": ["cancer-colorrectal"],
 "enfermedades/sindrome-de-lynch-y-poliposis": ["sindrome-de-lynch", "poliposis-adenomatosa-familiar"], "enfermedades/cancer-de-pancreas": ["cancer-de-pancreas", "adenocarcinoma-de-pancreas"],
 "enfermedades/cancer-de-vias-biliares": ["colangiocarcinoma", "cancer-de-vesicula-biliar"], "enfermedades/varices-esofagicas": ["varices-esofagicas", "hipertension-portal"],
 "enfermedades/intoxicacion-alimentaria": ["intoxicacion-alimentaria", "salmonelosis"], "enfermedades/gastroenteritis-aguda": ["gastroenteritis", "diarrea"],
 "enfermedades/hepatotoxicidad-por-farmacos": ["hepatotoxicidad", "lesion-hepatica-inducida-por-farmacos"], "enfermedades/tumores-neuroendocrinos-y-gist": ["tumor-neuroendocrino", "tumor-del-estroma-gastrointestinal"],
 "enfermedades/obstruccion-intestinal": ["obstruccion-intestinal", "ileo"], "enfermedades/enfermedad-de-whipple-y-enteropatias-raras": ["enfermedad-de-whipple"],
 "enfermedades/alergia-a-la-proteina-de-leche": ["alergia-a-la-leche"], "enfermedades/intolerancia-a-la-lactosa": ["intolerancia-a-la-lactosa"],
})
E = {k: [s for s in v if s in enf] for k, v in E.items()}
E = {k: v for k, v in E.items() if v}
F = {
 "farmacos/inhibidores-de-la-bomba-de-protones": "omeprazol esomeprazol pantoprazol lansoprazol rabeprazol",
 "farmacos/antiacidos-y-alginatos": "almagato magaldrato famotidina ranitidina alginato-sodico",
 "farmacos/procineticos-y-antiemeticos": "metoclopramida domperidona ondansetron cinitaprida",
 "farmacos/laxantes": "macrogol lactulosa senosidos bisacodilo plantago-ovata linaclotida prucaloprida picosulfato-sodico",
 "farmacos/antidiarreicos-y-antiespasmodicos": "loperamida racecadotrilo butilescopolamina mebeverina otilonio-bromuro",
 "farmacos/neuromoduladores-intestinales": "amitriptilina nortriptilina duloxetina",
 "farmacos/aminosalicilatos": "mesalazina sulfasalazina",
 "farmacos/corticoides-en-digestivo": "budesonida prednisona",
 "farmacos/inmunomoduladores-tiopurinas-y-metotrexato": "azatioprina mercaptopurina metotrexato",
 "farmacos/biologicos-anti-tnf": "infliximab adalimumab golimumab certolizumab",
 "farmacos/otros-biologicos-vedolizumab-e-il-23": "vedolizumab ustekinumab risankizumab mirikizumab guselkumab",
 "farmacos/moleculas-pequenas-jak-y-s1p": "tofacitinib upadacitinib filgotinib ozanimod etrasimod",
 "farmacos/antivirales-de-hepatitis": "tenofovir entecavir sofosbuvir-velpatasvir glecaprevir-pibrentasvir",
 "farmacos/acido-ursodesoxicolico-y-farmacos-colestasis": "acido-ursodesoxicolico acido-obeticolico colestiramina",
 "farmacos/farmacos-de-la-cirrosis": "espironolactona furosemida propranolol carvedilol lactulosa rifaximina terlipresina",
 "farmacos/enzimas-pancreaticas": "pancreatina",
 "farmacos/antibioticos-en-digestivo": "amoxicilina claritromicina metronidazol vancomicina fidaxomicina rifaximina bismuto",
 "farmacos/farmacos-que-danan-el-aparato-digestivo": "ibuprofeno naproxeno acido-acetilsalicilico diclofenaco",
}
def cache(name):
    p = f"{S}/{name}"; return p, (json.load(open(p)) if os.path.exists(p) else {})
HP, h1 = cache("h1_gastro.json")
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
    if ok: MEDICA[k] = ok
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
    o.write("# Generado por tools/gen_enlaces_gastro.py. Medicapedia: historia de enfermedades y fármacos. Farmacos.ai: fichas de medicamentos.\n")
    for n in ["MEDICA", "MEDICA_T", "MEDICA_EN", "MEDICA_F", "MEDICA_FT", "FARMA", "DRUG", "DRUG_EN", "DRUG_EN_T"]:
        o.write(f"{n} = " + pprint.pformat(globals()[n], width=160) + "\n")
print(len(MEDICA), "enf;", len(MEDICA_F), "f;", len(FARMA), "farma;", len(DRUG), "drugs; no en farmacos.ai:", miss)
print("enf sin medicapedia:", [k for k in E if k not in MEDICA])
