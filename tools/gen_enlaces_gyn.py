"""Genera src/enlaces.py para Gynecolopedia: enlaces a Farmacos.ai. Uso: python3 tools/gen_enlaces_gyn.py tools/links"""
import os, sys, pprint
S = sys.argv[1]
FA = dict(zip(open(f"{S}/fa_es.txt").read().split(), open(f"{S}/fa_en.txt").read().split()))
F = {
 "farmacos/anticonceptivos-hormonales": "levonorgestrel desogestrel dienogest medroxiprogesterona",
 "farmacos/estrogenos-y-progestagenos-en-la-menopausia": "estradiol progesterona medroxiprogesterona",
 "farmacos/tibolona": "tibolona", "farmacos/ospemifeno-y-prasterona": "ospemifeno",
 "farmacos/analogos-de-la-gnrh-y-relugolix": "leuprorelina", "farmacos/dienogest": "dienogest",
 "farmacos/acido-tranexamico": "acido-tranexamico", "farmacos/letrozol-y-citrato-de-clomifeno": "letrozol clomifeno",
 "farmacos/oxitocina-y-carbetocina": "oxitocina", "farmacos/misoprostol-y-mifepristona": "misoprostol",
 "farmacos/aspirina-para-prevenir-la-preeclampsia": "acido-acetilsalicilico", "farmacos/progesterona-en-el-embarazo": "progesterona",
 "farmacos/tamoxifeno-e-inhibidores-de-la-aromatasa": "tamoxifeno anastrozol letrozol exemestano",
 "tratamientos/tratamiento-del-sangrado-uterino": "acido-tranexamico levonorgestrel medroxiprogesterona ibuprofeno naproxeno sulfato-ferroso",
 "tratamientos/tratamientos-hormonales": "estradiol progesterona levonorgestrel dienogest leuprorelina",
 "tratamientos/tratamiento-medico-de-la-endometriosis": "dienogest leuprorelina ibuprofeno naproxeno",
 "tratamientos/tratamiento-de-infecciones-ginecologicas": "metronidazol clindamicina fluconazol clotrimazol doxiciclina azitromicina ceftriaxona aciclovir valaciclovir",
 "tratamientos/tratamientos-para-la-menopausia": "estradiol progesterona tibolona ospemifeno",
 "tratamientos/tratamiento-sistemico-del-cancer-ginecologico": "pembrolizumab",
 "tratamientos/estimulacion-ovarica": "letrozol clomifeno", "tratamientos/anticoncepcion-individualizada": "levonorgestrel desogestrel medroxiprogesterona",
 "tratamientos/prevencion-y-tratamiento-de-complicaciones-hipertensivas": "labetalol metildopa acido-acetilsalicilico",
 "tratamientos/tratamiento-de-la-diabetes-gestacional": "metformina", "tratamientos/corticoides-antenatales": "betametasona dexametasona",
 "tratamientos/induccion-y-conduccion-del-parto": "oxitocina misoprostol", "tratamientos/analgesia-obstetrica": "paracetamol",
 "tratamientos/tratamiento-de-la-hemorragia-posparto": "oxitocina misoprostol acido-tranexamico",
 "tratamientos/apoyo-a-la-lactancia-y-recuperacion-posparto": "paracetamol ibuprofeno cabergolina",
 "ginecologia/dismenorrea": "ibuprofeno naproxeno", "ginecologia/sangrado-menstrual-abundante": "acido-tranexamico levonorgestrel",
 "ginecologia/sindrome-de-ovario-poliquistico": "metformina letrozol", "ginecologia/endometriosis": "dienogest",
 "ginecologia/candidiasis-vulvovaginal": "fluconazol clotrimazol", "ginecologia/vaginosis-bacteriana": "metronidazol clindamicina",
 "ginecologia/tricomoniasis": "metronidazol", "ginecologia/enfermedad-inflamatoria-pelvica": "ceftriaxona doxiciclina metronidazol",
 "ginecologia/clamidia": "doxiciclina azitromicina", "ginecologia/gonorrea": "ceftriaxona", "ginecologia/herpes-genital": "aciclovir valaciclovir",
 "ginecologia/vejiga-hiperactiva": "oxibutinina solifenacina mirabegron", "ginecologia/incontinencia-urinaria-de-esfuerzo": "duloxetina",
 "ginecologia/hiperprolactinemia": "cabergolina bromocriptina", "ginecologia/terapia-hormonal-de-la-menopausia": "estradiol progesterona tibolona",
 "ginecologia/salud-osea-tras-la-menopausia": "alendronato denosumab raloxifeno colecalciferol",
 "ginecologia/sindrome-genitourinario-de-la-menopausia": "estradiol ospemifeno", "ginecologia/cancer-de-mama": "tamoxifeno anastrozol letrozol exemestano",
 "ginecologia/infeccion-urinaria-en-la-mujer": "fosfomicina nitrofurantoina",
 "obstetricia/nutricion-y-suplementacion-en-el-embarazo": "acido-folico sulfato-ferroso", "obstetricia/anemia-en-el-embarazo": "sulfato-ferroso",
 "obstetricia/preeclampsia-y-eclampsia": "acido-acetilsalicilico labetalol metildopa", "obstetricia/hipertension-gestacional": "labetalol metildopa",
 "obstetricia/diabetes-gestacional": "metformina", "obstetricia/enfermedad-tromboembolica-en-el-embarazo": "enoxaparina",
 "obstetricia/tiroides-y-embarazo": "levotiroxina", "obstetricia/induccion-del-parto": "oxitocina misoprostol",
 "obstetricia/hemorragia-posparto": "oxitocina misoprostol acido-tranexamico", "obstetricia/amenaza-de-parto-prematuro": "betametasona",
 "obstetricia/perdida-gestacional-temprana": "misoprostol", "obstetricia/consulta-preconcepcional": "acido-folico",
 "salud-reproductiva/anticoncepcion-solo-con-progestagenos": "desogestrel levonorgestrel", "salud-reproductiva/anticoncepcion-de-urgencia": "levonorgestrel",
 "salud-reproductiva/dispositivos-intrauterinos": "levonorgestrel", "salud-reproductiva/inyeccion-anticonceptiva": "medroxiprogesterona",
 "salud-reproductiva/trastornos-de-la-ovulacion": "letrozol clomifeno metformina", "salud-reproductiva/interrupcion-del-embarazo-y-atencion-posterior": "misoprostol",
}
ACC = {"Acido tranexamico": "Ácido tranexámico", "Acido acetilsalicilico": "Ácido acetilsalicílico", "Acido folico": "Ácido fólico", "Clomifeno": "Clomifeno"}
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
    o.write("# Generado por tools/gen_enlaces_gyn.py. Farmacos.ai: fichas de medicamentos.\n")
    for n, val in [("MEDICA", {}), ("MEDICA_T", {}), ("MEDICA_EN", {}), ("MEDICA_F", {}), ("MEDICA_FT", {}), ("FARMA", FARMA), ("DRUG", DRUG), ("DRUG_EN", DRUG_EN), ("DRUG_EN_T", DRUG_EN_T)]:
        o.write(f"{n} = " + pprint.pformat(val, width=160) + "\n")
print(len(FARMA), "fichas;", len(DRUG), "fármacos; no están en farmacos.ai:", sorted(miss))
