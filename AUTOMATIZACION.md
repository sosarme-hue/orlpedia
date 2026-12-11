# Blog de Oralpedia: una entrada nueva cada dos días

Alex lo pidió el 7-12-2026: «el blog debería salir en la home y actualizarse automáticamente cada dos días guardando el histórico».

## Repos y ramas
- Código fuente: https://github.com/sosarme-hue/oralpedia, rama `claude/project-thread-xe9u7x` (build.py, build_extra.py, src/, assets/, tools/, _img/). Clónala en /home/user/oralpedia.
- Web generada: rama `main` del mismo repo (solo dist). tools/publicar-oral.sh la clona en /home/user/oral-web, copia dist y hace push.
- pip install markdown pillow

## Entrada nueva (solo se añade; nunca se borra ni se edita una entrada antigua)
- `src/blog/es/AAAA-MM-DD-slug.md` y `src/blog/en/AAAA-MM-DD-slug-en.md`, con la fecha de hoy.
- Cabecera ES: `title`, `desc`, `health: si`. Cabecera EN: lo mismo + `es: <slug español sin fecha>`.
- 700-1.200 palabras, castellano de España (la EN en inglés británico). Estilo: las entradas del 2026-12-06.
- Enlaces internos relativos a fichas que existan: `../../<sección-es>/<slug-es>/` (también en la EN: build.py los traduce). Comprueba que existen en src/es (ver CATALOGO.txt).
- Final «## Fuentes» / «## Sources» con 3-5 referencias reales; no inventes cifras, DOI ni URL.
- Sin dosis ni pautas individuales; urgencias, 112. Revisa los temas ya publicados en src/blog/es para no repetir.

## Generar, comprobar y publicar
1. `python3 tools/check.py` (0 errores) y `python3 build.py`.
2. Comprueba que existen dist/blog/<slug>/ y dist/en/blog/<slug-en>/, que la portada (dist/index.html y dist/en/index.html) muestra la entrada nueva en el bloque Blog y que `python3 tools/checklinks.py dist` no da enlaces rotos nuevos.
3. `bash tools/publicar-oral.sh "Blog: <título>"` (genera con GX_REMOTO=1 y hace push a main).
4. Commit de los .md nuevos en la rama de código fuente y push (nunca force push).
5. Hostinger: `hosting_git_deploy-website-repository` (username u235595016, domain oralpedia.org, repository_url https://github.com/sosarme-hue/oralpedia.git, branch main, directory ""). Verifica con `hosting_files_list-website-and-directories` que aparece blog/<slug>/: el deploy puede decir «up to date» aunque sí haya hecho pull.
6. Nunca: borrar public_html ni assets/img del servidor (las fotos se descargan allí y no están en el repo), usar hosting_websites_deploy-static-site-archive, force push.
