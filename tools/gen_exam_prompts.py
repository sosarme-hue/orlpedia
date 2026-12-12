import os
R="/home/user/orlpedia"
rows=[l.rstrip("\n").split("|") for l in open(f"{R}/CATALOGO.txt") if "|" in l and not l.startswith("#")]
def cat(r):
    s,slug,g=r[0],r[3],r[7]
    if s=="enfermedades":
        if g in("Oído externo y medio","Audición y acúfenos"): return "oido"
        if g=="Equilibrio y otoneurología": return "equilibrio"
        if g.startswith("Oído en la infancia"): return "equilibrio" if ("facial" in slug or "ramsay" in slug) else "oido"
        if g in("Rinitis y obstrucción nasal","Senos paranasales","Olfato, sangrado y traumatismos","Rinología avanzada y base del cráneo"): return "nariz"
        if g in("Faringe, amígdalas y boca","Laringe y voz","Deglución y vía aérea"): return "garganta-voz"
        return "cabeza-cuello"
    if s=="audiologia": return "audiologia"
    if s in("oido-nariz-y-garganta","sintomas","urgencias"): return "urgencias-sintomas"
    if s in("pruebas","tratamientos","farmacos"): return "pruebas-tratamientos-farmacos"
    return "guias-historia"
os.makedirs(f"{R}/tools/prompts-exam",exist_ok=True)
N=20
for k in range(N):
    lote=k//4+1; part=k%4+1
    mine=rows[k::N]
    lines="\n".join(f"- src/es/{r[0]}/{r[2]}-{r[3]}.md  → ref `{r[0]}/{r[3]}/`  → cat `{cat(r)}`  ({r[5]})" for r in mine)
    p=f"""Encargo: escribir 50 preguntas tipo test bilingües (ES/EN) para el examen nº {lote} de Orlpedia (parte {part} de 4). Lee primero {R}/tools/prompt-exam-orl.txt (formato y reglas) y síguelo al pie de la letra.

Escribe el resultado en {R}/tools/exam/out/lote{lote}/q{part}.txt (crea la carpeta si no existe).

Fichas que te tocan (léelas enteras; las preguntas salen de su contenido):
{lines}

Reparto: unas 2-3 preguntas por ficha hasta llegar exactamente a 50. De las 50, exactamente 10 deben ser de audiología y logopedia (nivel `aud`, con la cat indicada para la ficha): audiometría, audífonos e implantes, cribado auditivo, rehabilitación vestibular, voz, deglución y logopedia, detección y criterios de derivación, sacadas de estas mismas fichas. Las otras 40 llevan nivel `est`. Al menos 15 con caso clínico breve.
Comprueba con: cd {R} && python3 tools/examenes/parse.py tools/exam/out/lote{lote} dist
(ignora avisos de los archivos q*.txt de compañeros). No toques ningún otro archivo, no ejecutes build.py ni uses /mnt/project-files. Responde en 2 líneas: archivo escrito, número de preguntas y si parse.py da avisos.
"""
    open(f"{R}/tools/prompts-exam/{k+1:02d}.txt","w").write(p)
print("ok")
