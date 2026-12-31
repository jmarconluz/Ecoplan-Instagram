#!/bin/bash
# baixa as fotos (Pexels, licenca que dispensa credito) e as fontes (SIL OFL) usadas pela cena
cd "$(dirname "$0")" && mkdir -p alta fontes
for i in 13463293 13463274 13463300 33786759; do [ -s alta/$i.jpg ] || curl -s -f -m 120 -o alta/$i.jpg "https://images.pexels.com/photos/$i/pexels-photo-$i.jpeg?cs=srgb&fm=jpg"; done
G=https://raw.githubusercontent.com/google/fonts/main/ofl
curl -s -f -o fontes/NotoSerifDisplay.ttf "$G/notoserifdisplay/NotoSerifDisplay%5Bwdth,wght%5D.ttf"
curl -s -f -o fontes/MontserratVar.ttf "$G/montserrat/Montserrat%5Bwght%5D.ttf"
python3 -c "
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as i
i(TTFont('fontes/MontserratVar.ttf'),{'wght':800}).save('fontes/Montserrat-ExtraBold.ttf')"
ls -la alta fontes
