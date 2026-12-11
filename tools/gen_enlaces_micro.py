"""Genera src/enlaces.py para Microbiolopedia: Medicapedia (enf/ y f/) y Farmacos.ai. Uso: python3 tools/gen_enlaces_micro.py links"""
import json, os, re, subprocess, sys, pprint
S = sys.argv[1]
enf = set(open(f"{S}/enf.txt").read().split()); fset = set(open(f"{S}/f.txt").read().split())
FA = dict(zip(open(f"{S}/fa_es.txt").read().split(), open(f"{S}/fa_en.txt").read().split()))
E = {
 "microorganismos/staphylococcus-aureus": ["sindrome-del-shock-toxico", "osteomielitis"], "microorganismos/streptococcus-pneumoniae": ["infeccion-neumococal", "neumonia"],
 "microorganismos/streptococcus-pyogenes": ["infeccion-estreptococica-de-grupo-a", "faringitis-estreptococica", "escarlatina", "fiebre-reumatica"],
 "microorganismos/streptococcus-agalactiae": ["infeccion-por-estreptococo-del-grupo-b"], "microorganismos/escherichia-coli": ["infeccion-urinaria", "diarrea-del-viajero"],
 "microorganismos/mycobacterium-tuberculosis": ["tuberculosis", "tuberculosis-farmaco-resistente"], "microorganismos/micobacterias-no-tuberculosas": ["infeccion-por-mycobacterium-avium-intracelulare", "lepra"],
 "microorganismos/neisseria-meningitidis": ["meningococcemia", "meningitis"], "microorganismos/neisseria-gonorrhoeae": ["gonorrea"], "microorganismos/chlamydia-y-mycoplasma": ["infeccion-por-clamidia", "tracoma", "psitacosis"],
 "microorganismos/treponema-pallidum": ["sifilis", "neurosifilis", "sifilis-congenita"], "microorganismos/clostridioides-difficile": ["infeccion-por-clostridioides-difficile", "colitis-seudomembranosa"],
 "microorganismos/clostridios-toxigenicos": ["tetanos", "botulismo"], "microorganismos/helicobacter-pylori": ["ulcera-peptica", "gastritis"],
 "microorganismos/salmonella-shigella-y-campylobacter": ["salmonelosis", "fiebre-tifoidea", "shigelosis", "campilobacteriosis"], "microorganismos/listeria-monocytogenes": ["listeriosis"],
 "microorganismos/legionella-pneumophila": ["legionelosis"], "microorganismos/haemophilus-y-bordetella": ["tos-ferina", "epiglotitis"], "microorganismos/borrelia-y-leptospira": ["enfermedad-de-lyme", "leptospirosis"],
 "microorganismos/brucella-coxiella-y-rickettsia": ["brucelosis", "fiebre-q", "fiebre-botonosa-mediterranea", "rickettsiosis"], "microorganismos/sars-cov-2": ["covid-19", "infeccion-por-coronavirus"],
 "microorganismos/vih": ["infeccion-por-el-virus-de-la-inmunodeficiencia-humana", "sida", "subtipos-de-vih"], "microorganismos/virus-de-la-gripe": ["gripe", "gripe-aviaria"],
 "microorganismos/virus-respiratorio-sincitial": ["bronquiolitis"], "microorganismos/hepatitis-a-y-e": ["hepatitis-a", "hepatitis-e"], "microorganismos/hepatitis-b-y-d": ["hepatitis-b", "hepatitis-d"],
 "microorganismos/hepatitis-c": ["hepatitis-c"], "microorganismos/herpes-simple": ["herpes-simple", "herpes-labial", "herpes-genital", "encefalitis-herpetica"], "microorganismos/varicela-zoster": ["varicela", "herpes-zoster"],
 "microorganismos/citomegalovirus": ["infeccion-congenita-por-citomegalovirus", "retinitis-por-citomegalovirus"], "microorganismos/virus-de-epstein-barr": ["mononucleosis-infecciosa"],
 "microorganismos/virus-del-papiloma-humano": ["virus-del-papiloma-humano", "papilomatosis-laringea"], "microorganismos/mpox": ["viruela-simica", "viruela"],
 "microorganismos/dengue-zika-y-chikungunya": ["dengue", "fiebre-del-zika", "chikungunya"], "microorganismos/virus-del-nilo-occidental-y-otros-arbovirus": ["fiebre-del-nilo-occidental", "fiebre-amarilla", "encefalitis-transmitida-por-garrapatas", "fiebre-hemorragica-de-crimea-congo"],
 "microorganismos/norovirus-y-rotavirus": ["rotaviral-gastroenteritis", "gastroenteritis"], "microorganismos/sarampion-rubeola-y-parotiditis": ["sarampion", "rubeola", "paperas"], "microorganismos/rabia": ["rabia"],
 "microorganismos/enterovirus-y-poliovirus": ["poliomielitis", "meningitis-viral"], "microorganismos/adenovirus-y-virus-respiratorios": ["resfriado-comun", "conjuntivitis"],
 "microorganismos/virus-hemorragicos-ebola": ["ebola", "fiebre-hemorragica-de-marburgo", "fiebre-de-lassa"], "microorganismos/candida": ["candidiasis", "candidiasis-oral", "candidiasis-vaginal"],
 "microorganismos/aspergillus": ["aspergilosis", "aspergilosis-broncopulmonar-alergica"], "microorganismos/cryptococcus": ["criptococosis"], "microorganismos/pneumocystis-jirovecii": ["neumocistosis"],
 "microorganismos/mucorales": ["mucormicosis"], "microorganismos/hongos-endemicos": ["histoplasmosis", "coccidioidomicosis", "blastomicosis", "paracoccidioidomicosis"],
 "microorganismos/dermatofitos": ["tina-de-la-cabeza", "tina-inguinal", "onicomicosis"], "microorganismos/malassezia-sporothrix-y-otros-hongos": ["pitiriasis-versicolor", "esporotricosis", "cromoblastomicosis"],
 "microorganismos/plasmodium": ["malaria"], "microorganismos/toxoplasma-gondii": ["toxoplasmosis"], "microorganismos/leishmania": ["leishmaniasis", "leishmaniasis-cutanea", "leishmaniosis-visceral"],
 "microorganismos/trypanosoma-cruzi": ["enfermedad-de-chagas", "tripanosomiasis-africana"], "microorganismos/giardia-y-cryptosporidium": ["giardiasis", "criptosporidiosis"], "microorganismos/entamoeba-histolytica": ["amebiasis"],
 "microorganismos/strongyloides-stercoralis": ["estrongiloidiasis"], "microorganismos/schistosoma": ["esquistosomiasis"], "microorganismos/taenia-y-echinococcus": ["teniasis", "neurocisticercosis", "equinococosis"],
 "microorganismos/helmintos-intestinales": ["ascariasis", "anquilostomiasis"], "microorganismos/trichomonas-vaginalis": ["tricomoniasis"], "microorganismos/sarna-y-piojos": ["sarna", "pediculosis"],
 "enfermedades/covid-19": ["covid-19"], "enfermedades/condicion-post-covid": ["covid-persistente"], "enfermedades/infeccion-por-vih": ["infeccion-por-el-virus-de-la-inmunodeficiencia-humana"],
 "enfermedades/sida-y-vih-avanzado": ["sida"], "enfermedades/infecciones-oportunistas-en-el-vih": ["infeccion-oportunista", "neumocistosis"], "enfermedades/resfriado-faringitis-y-amigdalitis": ["resfriado-comun", "faringitis", "amigdalitis"],
 "enfermedades/sinusitis-y-otitis": ["sinusitis", "otitis-media", "otitis-externa"], "enfermedades/gripe": ["gripe"], "enfermedades/bronquiolitis-y-bronquitis": ["bronquiolitis", "bronquitis"],
 "enfermedades/neumonia-adquirida-en-la-comunidad": ["neumonia", "neumonia-viral"], "enfermedades/tuberculosis": ["tuberculosis", "tuberculosis-pulmonar", "tuberculosis-miliar"], "enfermedades/tos-ferina": ["tos-ferina"],
 "enfermedades/meningitis": ["meningitis", "meningitis-viral", "meningitis-tuberculosa"], "enfermedades/encefalitis": ["encefalitis", "encefalitis-herpetica"], "enfermedades/absceso-cerebral-y-neuroinfecciones": ["neurocisticercosis"],
 "enfermedades/sepsis-y-shock-septico": ["sepsis", "choque-septico"], "enfermedades/endocarditis-infecciosa": ["endocarditis-infecciosa"], "enfermedades/gastroenteritis-aguda": ["gastroenteritis", "diarrea"],
 "enfermedades/intoxicaciones-alimentarias": ["salmonelosis", "botulismo", "listeriosis"], "enfermedades/colitis-por-clostridioides-difficile": ["infeccion-por-clostridioides-difficile", "colitis-seudomembranosa"],
 "enfermedades/hepatitis-viricas": ["hepatitis-viral", "hepatitis-a", "hepatitis-b", "hepatitis-c"], "enfermedades/infecciones-intraabdominales": ["peritonitis", "apendicitis", "diverticulitis", "colecistitis"],
 "enfermedades/infeccion-urinaria": ["infeccion-urinaria", "cistitis", "pielonefritis"], "enfermedades/sifilis": ["sifilis", "neurosifilis"], "enfermedades/gonorrea-y-clamidia": ["gonorrea", "infeccion-por-clamidia"],
 "enfermedades/vaginitis-y-vaginosis": ["vaginosis-bacteriana", "candidiasis-vaginal", "tricomoniasis"], "enfermedades/celulitis-erisipela-e-impetigo": ["celulitis", "erisipela", "impetigo"],
 "enfermedades/fascitis-necrosante": ["fascitis-necrotizante"], "enfermedades/osteomielitis-y-artritis-septica": ["osteomielitis", "artritis-septica"], "enfermedades/conjuntivitis-y-queratitis": ["conjuntivitis", "queratitis", "queratitis-por-acanthamoeba"],
 "enfermedades/infecciones-odontogenas-y-de-la-boca": ["gingivitis", "estomatitis-herpetica", "candidiasis-oral"], "enfermedades/infecciones-en-el-embarazo-y-congenitas": ["infeccion-transmitida-verticalmente", "sindrome-de-rubeola-congenita", "sifilis-congenita"],
 "enfermedades/infecciones-del-recien-nacido": ["sepsis-neonatal", "conjuntivitis-neonatal", "herpes-simple-neonatal"], "enfermedades/infecciones-en-inmunodeprimidos-y-trasplantados": ["infeccion-oportunista"],
 "enfermedades/fiebre-del-viajero": ["diarrea-del-viajero", "malaria", "dengue"], "enfermedades/malaria": ["malaria"], "enfermedades/zoonosis-y-picaduras": ["enfermedad-de-lyme", "fiebre-botonosa-mediterranea", "brucelosis", "rabia"],
 "enfermedades/infecciones-relacionadas-con-la-asistencia-sanitaria": ["infeccion-nosocomial"],
}
F = {
 "farmacos/penicilinas": "bencilpenicilina amoxicilina ampicilina cloxacilina piperacilina amoxicilina-acido-clavulanico bencilpenicilina-benzatina",
 "farmacos/cefalosporinas": "cefalexina cefuroxima cefixima ceftriaxona cefotaxima ceftazidima cefepima cefadroxilo cefditoreno",
 "farmacos/carbapenemicos-y-nuevos-betalactamicos": "meropenem ertapenem", "farmacos/macrolidos": "azitromicina claritromicina eritromicina",
 "farmacos/quinolonas": "ciprofloxacino levofloxacino moxifloxacino norfloxacino ofloxacino", "farmacos/aminoglucosidos": "gentamicina tobramicina estreptomicina",
 "farmacos/glucopeptidos-y-antibioticos-frente-a-grampositivos": "vancomicina daptomicina linezolida linezolid", "farmacos/tetraciclinas-y-cotrimoxazol": "doxiciclina minociclina tetraciclina cotrimoxazol trimetoprima-sulfametoxazol",
 "farmacos/antibioticos-urinarios": "fosfomicina nitrofurantoina trimetoprima", "farmacos/metronidazol-y-antibioticos-frente-a-anaerobios": "metronidazol clindamicina",
 "farmacos/antituberculosos": "isoniazida rifampicina pirazinamida etambutol estreptomicina", "farmacos/antirretrovirales": "dolutegravir emtricitabina-tenofovir tenofovir zidovudina lamivudina efavirenz darunavir raltegravir maraviroc",
 "farmacos/antivirales-de-la-gripe-y-la-covid": "oseltamivir zanamivir nirmatrelvir-ritonavir remdesivir", "farmacos/antiherpeticos": "aciclovir valaciclovir famciclovir ganciclovir valganciclovir",
 "farmacos/antivirales-de-las-hepatitis": "sofosbuvir-velpatasvir entecavir tenofovir ribavirina interferon", "farmacos/antifungicos": "fluconazol itraconazol voriconazol anfotericina-b nistatina clotrimazol terbinafina ketoconazol",
 "farmacos/antipaludicos": "cloroquina quinina artemeter artemisina hidroxicloroquina", "farmacos/antiparasitarios": "albendazol mebendazol ivermectina prazicuantel permetrina",
 "farmacos/vacunas": "vacuna vacuna-bcg vacuna-triple-virica vacuna-contra-la-gripe vacuna-contra-la-covid-19 vacuna-contra-el-virus-del-papiloma-humano vacuna-contra-la-hepatitis-b vacuna-contra-la-poliomielitis",
 "enfermedades/infeccion-urinaria": "fosfomicina nitrofurantoina cefuroxima", "enfermedades/gripe": "oseltamivir", "enfermedades/covid-19": "nirmatrelvir-ritonavir",
 "enfermedades/tuberculosis": "isoniazida rifampicina", "enfermedades/infeccion-tuberculosa-latente": "isoniazida rifampicina", "enfermedades/infeccion-por-vih": "dolutegravir emtricitabina-tenofovir",
 "enfermedades/sifilis": "bencilpenicilina-benzatina doxiciclina", "enfermedades/gonorrea-y-clamidia": "ceftriaxona doxiciclina azitromicina", "enfermedades/vaginitis-y-vaginosis": "metronidazol clotrimazol fluconazol",
 "enfermedades/celulitis-erisipela-e-impetigo": "cefalexina cloxacilina mupirocina acido-fusidico", "enfermedades/colitis-por-clostridioides-difficile": "vancomicina",
 "enfermedades/malaria": "", "enfermedades/neumonia-adquirida-en-la-comunidad": "amoxicilina levofloxacino azitromicina", "enfermedades/resfriado-faringitis-y-amigdalitis": "amoxicilina",
 "enfermedades/sinusitis-y-otitis": "amoxicilina amoxicilina-acido-clavulanico", "microorganismos/sarna-y-piojos": "permetrina ivermectina", "microorganismos/helmintos-intestinales": "mebendazol albendazol",
 "microorganismos/dermatofitos": "terbinafina", "microorganismos/herpes-simple": "aciclovir valaciclovir", "microorganismos/varicela-zoster": "aciclovir valaciclovir",
 "microorganismos/helicobacter-pylori": "omeprazol amoxicilina claritromicina metronidazol", "microorganismos/hepatitis-c": "sofosbuvir-velpatasvir", "microorganismos/hepatitis-b-y-d": "entecavir tenofovir",
}
def cache(name):
    p = f"{S}/{name}"; return p, (json.load(open(p)) if os.path.exists(p) else {})
HP, h1 = cache("h1_micro.json")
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
    o.write("# Generado por tools/gen_enlaces_micro.py. Medicapedia: historia de enfermedades y fármacos. Farmacos.ai: fichas de medicamentos.\n")
    for n in ["MEDICA", "MEDICA_T", "MEDICA_EN", "MEDICA_F", "MEDICA_FT", "FARMA", "DRUG", "DRUG_EN", "DRUG_EN_T"]:
        o.write(f"{n} = " + pprint.pformat(globals()[n], width=160) + "\n")
print(len(MEDICA), "enf;", len(MEDICA_F), "f;", len(FARMA), "farma;", len(DRUG), "drugs; no en farmacos.ai:", miss)
print("enf sin medicapedia:", [k for k in E if k not in MEDICA])
