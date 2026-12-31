#!/bin/bash
# baixa as fotos (Pexels e Unsplash, licenças que dispensam crédito) e as fontes (pelo baixar.sh do Ano Novo)
cd "$(dirname "$0")" && mkdir -p alta
for i in 40600589 13169763 12635776 32601600 1905054 9118920 1128122; do [ -s alta/$i.jpg ] || curl -s -f -m 180 -o alta/$i.jpg "https://images.pexels.com/photos/$i/pexels-photo-$i.jpeg?cs=srgb&fm=jpg"; done
for i in 1586771107445-d3ca888129ff 1782768752540-f7daed386b1f; do [ -s alta/u$i.jpg ] || curl -s -f -m 180 -o alta/u$i.jpg "https://images.unsplash.com/photo-$i?fm=jpg&q=92&w=5000"; done
[ -s ../ano_novo_2027/fontes/NotoSerifDisplay.ttf ] || bash ../ano_novo_2027/baixar.sh
ls -la alta
