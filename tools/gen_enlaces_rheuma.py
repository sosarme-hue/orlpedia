"""Genera src/enlaces.py para Rheumatopedia: Medicapedia (enf/ y f/) y Farmacos.ai. Uso: python3 tools/gen_enlaces_rheuma.py tools/links"""
import json, os, re, subprocess, sys, pprint
S = sys.argv[1]
enf = set(open(f"{S}/enf.txt").read().split()); fset = set(open(f"{S}/f.txt").read().split())
FA = dict(zip(open(f"{S}/fa_es.txt").read().split(), open(f"{S}/fa_en.txt").read().split()))
E = {
 "artritis-reumatoide": "artritis-reumatoide sindrome-de-felty", "artritis-psoriasica": "artritis-psoriasica",
 "espondiloartritis-axial": "espondilitis-anquilosante espondiloartropatia", "espondiloartritis-periferica": "espondiloartropatia",
 "artritis-reactiva": "artritis-reactiva", "artritis-indiferenciada": "artritis",
 "lupus-eritematoso-sistemico": "lupus-eritematoso lupus-eritematoso-inducido-por-farmacos", "enfermedad-de-sjogren": "sindrome-de-sjogren",
 "esclerosis-sistemica": "esclerodermia-sistemica esclerodermia", "enfermedad-mixta-del-tejido-conectivo": "enfermedad-mixta-del-tejido-conectivo",
 "conectivopatia-indiferenciada": "conectivopatia", "dermatomiositis": "dermatomiositis polimiositis", "miopatia-necrosante-inmunomediada": "miopatia-inflamatoria",
 "sindrome-antisintetasa": "sindrome-antisintetasa", "miositis-por-cuerpos-de-inclusion": "miositis-por-cuerpos-de-inclusion",
 "sindrome-antifosfolipido": "sindrome-antifosfolipido", "arteritis-de-celulas-gigantes": "arteritis-de-celulas-gigantes",
 "arteritis-de-takayasu": "arteritis-de-takayasu", "granulomatosis-con-poliangeitis": "granulomatosis-con-poliangitis",
 "poliangeitis-microscopica": "vasculitis", "granulomatosis-eosinofilica-con-poliangeitis": "sindrome-de-churg-strauss",
 "poliarteritis-nudosa": "poliarteritis-nodosa", "vasculitis-por-iga": "purpura-de-schonlein-henoch", "vasculitis-crioglobulinemica": "crioglobulinemia",
 "enfermedad-de-behcet": "sindrome-de-behcet", "gota": "gota hiperuricemia", "deposito-de-pirofosfato-calcico": "condrocalcinosis",
 "deposito-de-fosfato-calcico-basico": "calcific-tendinitis", "artropatia-por-hemocromatosis": "hemocromatosis-hereditaria hemocromatosis",
 "fiebre-mediterranea-familiar": "fiebre-mediterranea", "deficit-de-mevalonato-cinasa": "mevalonic-aciduria",
 "enfermedad-de-still-del-adulto": "artritis-juvenil-idiopatica-sistemica", "policondritis-recidivante": "policondritis-recidivante",
 "enfermedad-relacionada-con-igg4": "enfermedad-relacionada-con-igg4", "osteomielitis-cronica-no-bacteriana": "osteomielitis",
 "artrosis-de-rodilla": "gonartrosis artrosis", "artrosis-de-cadera": "artrosis", "artrosis-de-manos": "artrosis", "artrosis-de-la-base-del-pulgar": "rizartrosis",
 "espondilosis-cervical": "espondilosis", "dolor-lumbar-inespecifico": "lumbalgia ciatica", "estenosis-del-canal-lumbar": "estenosis-espinal",
 "hiperostosis-esqueletica-difusa": "hiperostosis-esqueletica-idiopatica-difusa", "osteoporosis-posmenopausica": "osteoporosis",
 "osteoporosis-en-el-varon": "osteoporosis", "osteoporosis-por-glucocorticoides": "osteoporosis", "fracturas-por-fragilidad": "fractura-de-cadera fractura-distal-del-radio fractura-patologica",
 "osteomalacia": "osteomalacia raquitismo", "enfermedad-osea-de-paget": "osteitis-deformante", "osteonecrosis": "osteonecrosis",
 "tendinopatia-del-manguito-rotador": "tendinitis-del-manguito-de-los-rotadores", "capsulitis-adhesiva": "capsulitis-adhesiva-del-hombro",
 "epicondilalgia-lateral": "epicondilitis", "tenosinovitis-de-de-quervain": "tenosinovitis-de-estiloides-radial", "dedo-en-resorte": "tenosinovitis",
 "sindrome-del-tunel-carpiano": "sindrome-del-tunel-carpiano", "sindrome-de-dolor-trocanterico": "bursitis", "tendinopatia-aquilea": "tendinitis-aquilea",
 "fascitis-plantar": "fascitis-plantar", "fibromialgia": "fibromialgia", "sindrome-de-dolor-regional-complejo": "sindrome-de-dolor-regional-complejo",
 "polimialgia-reumatica": "polimialgia-reumatica", "artritis-idiopatica-juvenil": "artritis-juvenil-idiopatica artritis-juvenil-idiopatica-sistemica",
 "enfermedad-de-kawasaki": "enfermedad-de-kawasaki", "artritis-septica": "artritis-septica", "artritis-de-lyme": "enfermedad-de-lyme",
 "fiebre-reumatica-aguda": "fiebre-reumatica", "sarcoidosis": "sarcoidosis", "fenomeno-de-raynaud": "fenomeno-de-raynaud",
 "uveitis-y-escleritis": "uveitis escleritis", "enfermedad-pulmonar-intersticial-autoinmune": "enfermedad-pulmonar-intersticial", "nefritis-lupica": "nefritis-lupica",
}
E = {f"enfermedades/{k}": [s for s in v.split() if s in enf] for k, v in E.items()}
E = {k: v for k, v in E.items() if v}
F = {
 "farmacos/metotrexato": "metotrexato", "farmacos/hidroxicloroquina": "hidroxicloroquina cloroquina", "farmacos/leflunomida": "leflunomida",
 "farmacos/sulfasalazina": "sulfasalazina", "farmacos/farmacos-anti-tnf": "adalimumab etanercept infliximab golimumab certolizumab",
 "farmacos/anti-il-6-tocilizumab-y-sarilumab": "tocilizumab sarilumab", "farmacos/anti-il-17-y-anti-il-23": "secukinumab ixekizumab bimekizumab ustekinumab guselkumab risankizumab",
 "farmacos/rituximab-y-abatacept": "rituximab abatacept", "farmacos/belimumab-y-anifrolumab": "belimumab anifrolumab",
 "farmacos/anti-il-1-anakinra-y-canakinumab": "anakinra canakinumab", "farmacos/micofenolato-azatioprina-y-ciclofosfamida": "micofenolato azatioprina ciclofosfamida",
 "farmacos/colchicina": "colchicina", "farmacos/alopurinol-y-febuxostat": "alopurinol febuxostat",
 "farmacos/bisfosfonatos": "alendronato risedronato ibandronato acido-zoledronico", "farmacos/denosumab": "denosumab",
 "farmacos/teriparatida-abaloparatida-y-romosozumab": "teriparatida abaloparatida romosozumab",
 "tratamientos/analgesicos-y-aine": "paracetamol ibuprofeno naproxeno diclofenaco celecoxib etoricoxib tramadol",
 "tratamientos/glucocorticoides": "cortisona prednisona prednisolona metilprednisolona dexametasona", "tratamientos/fame-convencionales": "metotrexato leflunomida sulfasalazina hidroxicloroquina",
 "tratamientos/biologicos-y-biosimilares": "adalimumab etanercept infliximab tocilizumab rituximab secukinumab",
 "tratamientos/inhibidores-de-jak": "tofacitinib baricitinib upadacitinib filgotinib",
 "tratamientos/inmunosupresores-y-terapias-de-organo": "azatioprina ciclofosfamida ciclosporina tacrolimus nintedanib",
 "tratamientos/tratamiento-de-la-gota": "colchicina alopurinol febuxostat probenecid", "tratamientos/tratamiento-de-la-osteoporosis": "alendronato risedronato acido-zoledronico denosumab teriparatida raloxifeno colecalciferol",
 "tratamientos/infiltraciones-y-artrocentesis": "triamcinolona metilprednisolona", "tratamientos/dolor-sueno-y-apoyo-psicologico": "duloxetina amitriptilina pregabalina",
 "enfermedades/fibromialgia": "amitriptilina duloxetina pregabalina", "enfermedades/fenomeno-de-raynaud": "nifedipino sildenafilo iloprost bosentan",
 "enfermedades/artritis-psoriasica": "apremilast", "enfermedades/enfermedad-de-behcet": "apremilast colchicina",
 "enfermedades/granulomatosis-eosinofilica-con-poliangeitis": "mepolizumab", "enfermedades/enfermedad-pulmonar-intersticial-autoinmune": "nintedanib",
}
def cache(name):
    p = f"{S}/{name}"; return p, (json.load(open(p)) if os.path.exists(p) else {})
HP, h1 = cache("h1_rheuma.json")
def title(path):
    if path not in h1:
        out = subprocess.run(["curl", "-s", "-m", "20", f"https://medicapedia.org/{path}.html"], capture_output=True, text=True).stdout
        m = re.search(r"<h1[^>]*>(.*?)</h1>", out, re.S); t = re.sub(r"<[^>]+>|\s+", " ", m.group(1)).strip() if m else None
        h1[path] = None if (not t or "Does Not Exist" in t) else t
        json.dump(h1, open(HP, "w"), ensure_ascii=False)
    return h1[path]
ACC = {"Acido zoledronico": "Ácido zoledrónico", "Metilprednisolona": "Metilprednisolona", "Ciclofosfamida": "Ciclofosfamida", "Zoledronic acid": "Zoledronic acid"}
def pretty(s):
    t = s.replace("-", " ").capitalize(); return ACC.get(t, t)
MEDICA, MEDICA_T, MEDICA_EN, MEDICA_F, MEDICA_FT, FARMA, DRUG, DRUG_EN, DRUG_EN_T = {}, {}, {}, {}, {}, {}, {}, {}, {}
for k, v in E.items():
    ok = [s for s in v if title("enf/" + s)]
    if ok: MEDICA[k] = ok
    for s in ok:
        MEDICA_T[s] = title("enf/" + s); t = title("en/enf/" + s)
        if t: MEDICA_EN[s] = t
for k, v in F.items():
    v = v.split()
    a = [s for s in v if s in fset and title("f/" + s)]
    if a and k.startswith(("farmacos/", "tratamientos/")): MEDICA_F[k] = a
    for s in a: MEDICA_FT[s] = title("f/" + s)
    b = [s for s in v if s in FA]
    if b: FARMA[k] = b
    for s in b: DRUG[s] = pretty(s); DRUG_EN[s] = FA[s]; DRUG_EN_T[FA[s]] = pretty(FA[s])
miss = sorted({s for v in F.values() for s in v.split()} - set(FA))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "enlaces.py")
with open(out, "w") as o:
    o.write("# Generado por tools/gen_enlaces_rheuma.py. Medicapedia: historia de enfermedades y fármacos. Farmacos.ai: fichas de medicamentos.\n")
    for n in ["MEDICA", "MEDICA_T", "MEDICA_EN", "MEDICA_F", "MEDICA_FT", "FARMA", "DRUG", "DRUG_EN", "DRUG_EN_T"]:
        o.write(f"{n} = " + pprint.pformat(globals()[n], width=160) + "\n")
print(len(MEDICA), "enf;", len(MEDICA_F), "f;", len(FARMA), "farma;", len(DRUG), "drugs; no en farmacos.ai:", miss)
print("enf sin medicapedia:", sorted(set(k for k in E) - set(MEDICA)))
