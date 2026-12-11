import os
ROOT="/home/user/work/rheuma"
rows=[l.rstrip("\n").split("|") for l in open(f"{ROOT}/CATALOGO.txt") if "|" in l and not l.startswith("#")]
EX={"enfermedades":"enfermedad","sintomas":"enfermedad","diagnostico":"prueba","escalas-y-valores":"prueba","tratamientos":"farmaco","farmacos":"farmaco","guias-de-actuacion":"guia","novedades":"novedad","personajes":"personaje","vivir-con-una-enfermedad-reumatica":"enfermedad","preguntas-frecuentes":"enfermedad"}
PFX={"enfermedades":"E","sintomas":"S","diagnostico":"D","escalas-y-valores":"V","tratamientos":"T","farmacos":"F","guias-de-actuacion":"G","novedades":"N","personajes":"P","vivir-con-una-enfermedad-reumatica":"C","preguntas-frecuentes":"Q"}
SIZE={"guias-de-actuacion":3,"personajes":5,"preguntas-frecuentes":5}
out=[]
secs=[]
for r in rows:
    if r[0] not in secs: secs.append(r[0])
for s in secs:
    it=[r for r in rows if r[0]==s]; n=SIZE.get(s,4)
    for k in range(0,len(it),n):
        lot=f"{PFX[s]}{k//n+1:02d}"; ch=it[k:k+n]
        ex=EX[s]
        lines="\n".join(f"- src/es/{r[0]}/{r[2]}-{r[3]}.md + src/en/{r[1]}/{r[2]}-{r[4]}.md — «{r[5]}» / «{r[6]}» (grupo: {r[7]} / {r[8]}; img: {r[9]})" for r in ch)
        p=f"""Eres redactor médico de Rheumatopedia (rheumatopedia.com), enciclopedia divulgativa de reumatología, autoinmunidad y salud musculoesquelética en español e inglés, hermana de Gastroenteropedia y Pulmonopedia. Hoy es 30 de noviembre de 2026.

Lee primero, enteros, {ROOT}/GUIA.md (estilo, extensión, rigor, cabecera, enlaces internos) y el catálogo {ROOT}/CATALOGO.txt (los enlaces internos y el campo rel solo pueden ir a slugs que estén en él). Lee también el ejemplo {ROOT}/tools/EJEMPLO-pulmo-{ex}.md (y para el inglés, {ROOT}/tools/EJEMPLO-pulmo-enfermedad-EN.md): es el modelo de formato, tono y profundidad, no de contenido.

Tu lote («{lot}»). Escribe cada ficha en español y su versión inglesa completa (inglés británico, misma profundidad, no un resumen), todas dentro de {ROOT}/:
{lines}

Requisitos clave:
- Textos 100 % propios: no copies ni parafrasees Rheumapedia.online ni ninguna otra web.
- Contenido amplio y profundo (extensiones de la guía), con tablas de interpretación, umbrales y tratamientos de elección, y el recuadro «En resumen» / «In brief».
- Fuentes actuales: al menos dos (mejor tres o más) de 2024-2026 por ficha clínica, y las guías citadas en su edición vigente (EULAR, ACR, SER, BSR, NICE, ASAS, GRAPPA, KDIGO, SEIOMM…). Usa la búsqueda web con moderación (unas 3-6 búsquedas por ficha) para confirmar la edición vigente y los datos recientes de los que dudes. No inventes cifras, ensayos, DOI ni URL; si dudas de un DOI, cita sin él. Conserva las condiciones y excepciones de cada recomendación terapéutica.
- Conecta síntoma, enfermedad, prueba, fármaco, escala y guía con enlaces internos del catálogo.
- Otros redactores trabajan en paralelo: no toques archivos que no sean los tuyos, no ejecutes build.py, no uses /mnt/project-files.
- Al terminar ejecuta python3 {ROOT}/tools/check.py con tus archivos y corrige todos los ERROR y, en lo posible, los avisos.

Respuesta final (máximo 120 palabras): archivos creados, palabras de cada ficha española y datos que no pudiste verificar.
"""
        open(f"{ROOT}/tools/prompts/{lot}.txt","w").write(p); out.append((lot,len(ch)))
print(len(out), out)
