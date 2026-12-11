import os
ROOT="/home/user/orlpedia"
rows=[l.rstrip("\n").split("|") for l in open(f"{ROOT}/CATALOGO.txt") if "|" in l and not l.startswith("#")]
EX={"oido-nariz-y-garganta":"enfermedad","sintomas":"enfermedad","enfermedades":"enfermedad","urgencias":"enfermedad","audiologia":"enfermedad","pruebas":"prueba","tratamientos":"farmaco","farmacos":"farmaco","guias":"guia","novedades":"novedad","historia":"personaje","personajes":"personaje","preguntas-frecuentes":"enfermedad"}
PFX={"oido-nariz-y-garganta":"O","sintomas":"S","enfermedades":"E","urgencias":"U","audiologia":"A","pruebas":"P","tratamientos":"T","farmacos":"F","guias":"G","novedades":"N","historia":"H","personajes":"K","preguntas-frecuentes":"Q"}
SIZE={"guias":4,"personajes":6,"preguntas-frecuentes":5,"historia":3}
os.makedirs(f"{ROOT}/tools/prompts",exist_ok=True)
out=[];secs=[]
for r in rows:
    if r[0] not in secs: secs.append(r[0])
for s in secs:
    it=[r for r in rows if r[0]==s]; n=SIZE.get(s,4)
    for k in range(0,len(it),n):
        lot=f"{PFX[s]}{k//n+1:02d}"; ch=it[k:k+n]; ex=EX[s]
        lines="\n".join(f"- src/es/{r[0]}/{r[2]}-{r[3]}.md + src/en/{r[1]}/{r[2]}-{r[4]}.md — «{r[5]}» / «{r[6]}» (grupo: {r[7]} / {r[8]}; img: {r[9]})" for r in ch)
        p=f"""Eres redactor médico de Orlpedia (orlpedia.com), enciclopedia bilingüe (castellano de España e inglés británico) de otorrinolaringología y cirugía de cabeza y cuello, hermana de Oculopedia y Oralpedia dentro de la red Medpedia. Hoy es 12 de diciembre de 2026.

Lee primero, enteros, {ROOT}/GUIA.md (estilo, extensión, rigor, cabecera, enlaces internos) y el catálogo {ROOT}/CATALOGO.txt (los enlaces internos y el campo rel solo pueden ir a slugs que estén en él). Lee también el ejemplo {ROOT}/tools/EJEMPLO-pulmo-{ex}.md (y para el inglés, {ROOT}/tools/EJEMPLO-pulmo-enfermedad-EN.md): es el modelo de formato, tono y profundidad, no de contenido.

Tu lote («{lot}»). Escribe cada ficha en español y su versión inglesa completa (inglés británico, misma profundidad, no un resumen), todas dentro de {ROOT}/:
{lines}

Requisitos clave:
- Alex pide la MÁXIMA calidad científica: contenido amplio y profundo (respeta el rango alto de palabras de la guía), con tablas (diagnóstico diferencial, clasificaciones, criterios de derivación, comparación de tratamientos) y el recuadro «En resumen» / «In brief».
- Textos 100 % propios: no copies ni parafrasees ninguna web.
- Fuentes actuales y fiables: las guías en su edición vigente (AAO-HNS, NICE, EPOS, ARIA, Bárány Society, SEORL-CCC, CODEPEH, OMS, NCCN/ESMO…) y los estudios clave, con al menos dos fuentes de 2023-2026 por ficha clínica cuando existan. Usa la búsqueda web con moderación (2-4 búsquedas por ficha) para confirmar ediciones vigentes y datos recientes de los que dudes. No inventes cifras, ensayos, DOI ni URL; si dudas de un DOI, cita sin él.
- Conecta síntoma, enfermedad, prueba, tratamiento, fármaco, audiología y guía con enlaces internos del catálogo (8-18 por ficha).
- Otros redactores trabajan en paralelo: no toques archivos que no sean los tuyos, no ejecutes build.py, no uses /mnt/project-files, no hagas git commit.
- Al terminar ejecuta python3 {ROOT}/tools/check.py con tus archivos y corrige todos los ERROR y, en lo posible, los avisos.
- Apunta en {ROOT}/tools/dudas/{lot}.txt los datos que no pudiste verificar (ficha por ficha).

Respuesta final (máximo 60 palabras): archivos creados, palabras de cada ficha española y si check.py da 0 errores.
"""
        open(f"{ROOT}/tools/prompts/{lot}.txt","w").write(p); out.append(lot)
print(len(out)); print(" ".join(out))
