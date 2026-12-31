# Ano Novo 2027 em vídeo (31/12/2026)

A mesma arte do Story, em movimento: 9 segundos, 1080 × 1920, 30 quadros por segundo, sem som. Serve para Story, Status do WhatsApp e, se um dia for o caso, Reel. O resultado está em `2027/01/2027-01-01_plantar-e-acreditar/story-v3112c.mp4`.

## O que acontece

- **Primeiro quadro:** "Feliz 2027" já na tela, ainda na madrugada. A logo entra antes de 1 segundo. Motivo: nos Reels de novembro, de 73% a 90% do público saiu nos 3 primeiros segundos.
- **0 a 2,3 s:** o sol nasce, a lavoura acende e o título sobe junto. A câmera recua e as folhas da frente descem.
- **1 a 2,6 s:** fé, paz, saúde, união e fartura, uma por vez.
- **2,8 s em diante:** a mensagem da Ecoplan. Nuvens, aves, folhas e poeira dourada continuam se mexendo até o fim.

## Como refazer ou adaptar

1. `bash ../baixar.sh` (fotos e fontes).
2. `bash monta.sh saida.mp4` faz tudo: `camadas.py` separa a arte em camadas, `texto.py` grava as letras, `quadros.py` compõe os quadros e o ffmpeg fecha o arquivo. Leva perto de 3 minutos.
3. Para olhar um momento antes: `python3 quadros.py foto 0 1.5 6` grava os quadros em `teste/`.

Para outra data especial, as peças são as mesmas: céu, palavra gigante, lavoura (antes e depois da luz), pessoa e folhas. Os tempos ficam em `quadros.py`, na função `quadro`, e os textos em `texto.py`.

## Cuidados

- **Sem trilha.** O dono da conta reprovou trilha gerada por código em 03/12/2026. O arquivo sai com a faixa de som muda, como os Reels já publicados.
- **Áreas livres.** Nada importante acima de y = 230, abaixo de y = 1650 nem à direita de x = 975 (botões do Instagram).
- Um arquivo com poucos quadros-chave evita que a imagem pareça pulsar; por isso o `-g 300`.
