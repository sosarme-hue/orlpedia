"""Genera src/enlaces.py para Pediatripedia: enlaces a Farmacos.ai. Uso: python3 tools/gen_enlaces_ped.py tools/links"""
import os, sys, pprint
S = sys.argv[1]
FA = dict(zip(open(f"{S}/fa_es.txt").read().split(), open(f"{S}/fa_en.txt").read().split()))
F = {
 "farmacos/paracetamol-en-la-infancia": "paracetamol", "farmacos/ibuprofeno-en-la-infancia": "ibuprofeno",
 "farmacos/amoxicilina-y-amoxicilina-clavulanico": "amoxicilina", "farmacos/cefalosporinas-en-pediatria": "cefuroxima cefixima cefadroxilo ceftriaxona",
 "farmacos/macrolidos-en-pediatria": "azitromicina claritromicina eritromicina", "farmacos/salbutamol": "salbutamol",
 "farmacos/corticoides-inhalados": "budesonida fluticasona beclometasona", "farmacos/montelukast": "montelukast",
 "farmacos/corticoides-orales-dexametasona-y-prednisolona": "dexametasona prednisolona prednisona", "farmacos/adrenalina-autoinyectable": "adrenalina",
 "farmacos/antihistaminicos-en-la-infancia": "cetirizina loratadina desloratadina dexclorfeniramina", "farmacos/ondansetron": "ondansetron",
 "farmacos/laxantes-en-la-infancia-macrogol": "macrogol lactulosa", "farmacos/hierro-oral": "sulfato-ferroso", "farmacos/vitamina-d-y-vitamina-k": "colecalciferol",
 "farmacos/metilfenidato-y-otros-farmacos-para-el-tdah": "metilfenidato lisdexanfetamina atomoxetina guanfacina",
 "farmacos/antiepilepticos-en-la-infancia": "acido-valproico levetiracetam carbamazepina lamotrigina", "farmacos/midazolam-bucal-e-intranasal": "midazolam",
 "farmacos/emolientes-y-corticoides-topicos": "hidrocortisona mometasona metilprednisolona",
 "tratamientos/antitermicos-y-manejo-de-la-fiebre": "paracetamol ibuprofeno", "tratamientos/uso-prudente-de-antibioticos-en-la-infancia": "amoxicilina azitromicina cefuroxima",
 "tratamientos/inhaladores-y-camaras-espaciadoras": "salbutamol budesonida fluticasona", "tratamientos/tratamiento-del-asma": "salbutamol budesonida fluticasona montelukast",
 "tratamientos/tratamiento-del-tdah": "metilfenidato lisdexanfetamina atomoxetina guanfacina", "tratamientos/sedacion-y-analgesia-para-procedimientos": "midazolam paracetamol ibuprofeno",
 "enfermedades/fiebre-en-el-nino": "paracetamol ibuprofeno", "enfermedades/faringoamigdalitis": "amoxicilina", "enfermedades/otitis-media-aguda": "amoxicilina ibuprofeno paracetamol",
 "enfermedades/sinusitis-en-la-infancia": "amoxicilina", "enfermedades/laringitis-aguda": "dexametasona adrenalina", "enfermedades/neumonia-en-la-infancia": "amoxicilina azitromicina",
 "enfermedades/tos-ferina": "azitromicina claritromicina", "enfermedades/gripe-y-covid-19-en-la-infancia": "oseltamivir paracetamol",
 "enfermedades/gastroenteritis-aguda": "ondansetron", "enfermedades/infeccion-urinaria-en-la-infancia": "fosfomicina cefuroxima cefixima cotrimoxazol",
 "enfermedades/meningitis": "ceftriaxona dexametasona", "enfermedades/varicela": "aciclovir", "enfermedades/escarlatina-y-estreptococo-del-grupo-a": "amoxicilina",
 "enfermedades/impetigo-y-otras-infecciones-de-la-piel": "mupirocina acido-fusidico cefadroxilo", "enfermedades/piojos-y-oxiuros": "permetrina mebendazol",
 "enfermedades/asma-infantil": "salbutamol budesonida fluticasona montelukast", "enfermedades/sibilancias-recurrentes-del-preescolar": "salbutamol budesonida montelukast",
 "enfermedades/rinitis-alergica": "cetirizina loratadina desloratadina mometasona budesonida", "enfermedades/anafilaxia-en-la-infancia": "adrenalina",
 "enfermedades/reflujo-gastroesofagico-del-lactante": "omeprazol esomeprazol", "enfermedades/estrenimiento-infantil": "macrogol lactulosa",
 "enfermedades/convulsiones-febriles": "midazolam paracetamol", "enfermedades/epilepsia-infantil": "acido-valproico levetiracetam carbamazepina lamotrigina",
 "enfermedades/tdah": "metilfenidato lisdexanfetamina atomoxetina guanfacina", "enfermedades/trastornos-del-sueno-en-la-infancia": "melatonina",
 "enfermedades/ansiedad-y-depresion-en-la-infancia": "fluoxetina sertralina", "enfermedades/anemia-ferropenica": "sulfato-ferroso",
 "enfermedades/hipotiroidismo-congenito-y-tiroides-en-la-infancia": "levotiroxina", "enfermedades/pubertad-precoz-y-retrasada": "leuprorelina",
 "enfermedades/hemangiomas-infantiles": "propranolol", "enfermedades/dermatitis-atopica": "hidrocortisona mometasona metilprednisolona",
 "enfermedades/urticaria": "cetirizina loratadina desloratadina", "enfermedades/escabiosis": "permetrina ivermectina", "enfermedades/raquitismo": "colecalciferol",
 "enfermedades/sindrome-nefrotico": "prednisona prednisolona", "enfermedades/enfermedad-celiaca": "", "enfermedades/purpura-trombocitopenica-inmune": "prednisona",
 "enfermedades/insuficiencia-suprarrenal": "hidrocortisona", "enfermedades/hiperplasia-suprarrenal-congenita": "hidrocortisona",
 "urgencias/crisis-de-asma": "salbutamol prednisolona dexametasona", "urgencias/convulsion-en-urgencias": "midazolam diazepam",
 "urgencias/dolor-en-el-nino-valoracion-y-alivio": "paracetamol ibuprofeno", "urgencias/heridas-mordeduras-y-picaduras": "amoxicilina",
 "nino-sano/suplementos-de-vitamina-d-hierro-y-yodo": "colecalciferol sulfato-ferroso",
}
ACC = {"Acido valproico": "Ácido valproico", "Acido fusidico": "Ácido fusídico", "Ondansetron": "Ondansetrón", "Sulfato ferroso": "Sulfato ferroso", "Acido tranexamico": "Ácido tranexámico", "Acido acetilsalicilico": "Ácido acetilsalicílico", "Acido folico": "Ácido fólico", "Clomifeno": "Clomifeno"}
def pretty(s):
    t = s.replace("-", " ").capitalize(); return ACC.get(t, t)
FARMA, DRUG, DRUG_EN, DRUG_EN_T = {}, {}, {}, {}
miss = set()
for k, v in F.items():
    b = [s for s in v.split() if s in FA]; miss |= {s for s in v.split() if s not in FA}
    if b: FARMA[k] = b
    for s in b: DRUG[s] = pretty(s); DRUG_EN[s] = FA[s]; DRUG_EN_T[FA[s]] = pretty(FA[s])
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "enlaces.py")
with open(out, "w") as o:
    o.write("# Generado por tools/gen_enlaces_ped.py. Farmacos.ai: fichas de medicamentos.\n")
    for n, val in [("MEDICA", {}), ("MEDICA_T", {}), ("MEDICA_EN", {}), ("MEDICA_F", {}), ("MEDICA_FT", {}), ("FARMA", FARMA), ("DRUG", DRUG), ("DRUG_EN", DRUG_EN), ("DRUG_EN_T", DRUG_EN_T)]:
        o.write(f"{n} = " + pprint.pformat(val, width=160) + "\n")
print(len(FARMA), "fichas;", len(DRUG), "fármacos; no están en farmacos.ai:", sorted(miss))
