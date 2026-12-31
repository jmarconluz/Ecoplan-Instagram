#!/bin/bash
# baixa as fotos (Pexels e Unsplash, licencas que dispensam credito) e as fontes (SIL OFL) usadas pela cena
cd "$(dirname "$0")" && mkdir -p alta fontes
for i in 13463293 13463274 13463300 39146044; do [ -s alta/$i.jpg ] || curl -s -f -m 120 -o alta/$i.jpg "https://images.pexels.com/photos/$i/pexels-photo-$i.jpeg?cs=srgb&fm=jpg"; done
for i in 1779043152010-3591365838aa 1562702076-c719c8796b8d; do [ -s alta/u$i.jpg ] || curl -s -f -m 180 -o alta/u$i.jpg "https://images.unsplash.com/photo-$i?fm=jpg&q=92&w=5000"; done
G=https://raw.githubusercontent.com/google/fonts/main/ofl
curl -s -f -o fontes/NotoSerifDisplay.ttf "$G/notoserifdisplay/NotoSerifDisplay%5Bwdth,wght%5D.ttf"
curl -s -f -o fontes/MontserratVar.ttf "$G/montserrat/Montserrat%5Bwght%5D.ttf"
python3 -c "
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as i
i(TTFont('fontes/MontserratVar.ttf'),{'wght':800}).save('fontes/Montserrat-ExtraBold.ttf')"
ls -la alta fontes
