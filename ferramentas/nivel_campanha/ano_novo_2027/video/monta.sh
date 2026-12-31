#!/bin/bash
# faz o video inteiro: camadas, letras, quadros (duas metades ao mesmo tempo) e o arquivo final, sem som. uso: bash video/monta.sh [saida.mp4]
set -e; cd "$(dirname "$0")/.."; SAIDA="${1:-video/story.mp4}"
python3 video/camadas.py 1.25; python3 video/texto.py
python3 video/quadros.py filme 0 135 video/p1.mp4 & A=$!; python3 video/quadros.py filme 135 270 video/p2.mp4 & B=$!; wait $A; wait $B
printf "file 'p1.mp4'\nfile 'p2.mp4'\n" > video/lista.txt
# faixa de som muda: o dono da conta reprovou trilha gerada por codigo (03/12/2026)
ffmpeg -y -loglevel error -f concat -safe 0 -i video/lista.txt -f lavfi -i anullsrc=r=48000:cl=stereo -map 0:v -map 1:a -shortest -c:v libx264 -preset slow -crf 19.5 -profile:v high -level 4.2 -pix_fmt yuv420p -g 300 -bf 0 -x264-params "ipratio=1.10:mbtree=0:qcomp=0.75:aq-mode=3:scenecut=0" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 64k -use_editlist 0 -movflags +faststart "$SAIDA"
ls -la "$SAIDA"
