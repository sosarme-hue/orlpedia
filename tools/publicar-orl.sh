#!/bin/bash
# Reconstruye Orlpedia y publica dist en la rama main de https://github.com/sosarme-hue/orlpedia
# (la que despliega Hostinger en public_html). Sustituye el contenido de main por dist, sin forzar el push.
# Uso: tools/publicar-orl.sh "Mensaje del commit"
set -e
P=/home/user/orlpedia; W=/home/user/orl-web; R=https://github.com/sosarme-hue/orlpedia.git
cd $P
cp tools/remoto.json _img/lista.json
GX_REMOTO=1 python3 build.py > /tmp/build-orl.log 2>&1 || { tail -5 /tmp/build-orl.log; exit 1; }
tail -1 /tmp/build-orl.log
for d in index.html en/index.html blog en/blog _img .htaccess sitemap.xml; do [ -e dist/$d ] || { echo "FALTA $d"; exit 1; }; done
# Los exámenes solo se exigen si hay banco de preguntas (tools/exam/out/lote1)
if ls tools/exam/out/lote1/q*.txt >/dev/null 2>&1; then for d in examenes en/exams; do [ -e dist/$d ] || { echo "FALTA $d"; exit 1; }; done; fi
if [ ! -d $W/.git ]; then
  if git ls-remote --exit-code $R main >/dev/null 2>&1; then git clone -q -b main $R $W
  else mkdir -p $W && cd $W && git init -q -b main && git remote add origin $R; fi
fi
cd $W
# Partir siempre del main remoto actual para que el push sea fast-forward
if git ls-remote --exit-code origin main >/dev/null 2>&1; then git fetch -q origin main && git checkout -q -B main origin/main; fi
find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -a $P/dist/. .
git add -A
git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "${1:-Orlpedia: web generada}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01MaQ7Sg7J74wmUR2nsMi3DG" || echo "sin cambios"
git push -q -u origin main && echo "main publicada"
