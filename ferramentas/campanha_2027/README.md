# Padrão 2027 do Instagram: nível de campanha

Pedido do dono da conta em 30/12/2026: "Vamos estabelecer um novo padrão de posts no Instagram. Com isso podemos estabelecer um novo padrão para 2027. Refaça as artes que tinha feito". É o padrão oficial das artes de 2027, no lugar do visual do Essencial.

## Regras

1. Uma foto real, na tela inteira. Sem bloco verde chapado, cartão, ícone, desenho ou faixa atrás do título.
2. Uma palavra ou um número gigante faz parte da cena: atrás do horizonte, da árvore e da máquina, no meio da lavoura ou pintado no talhão visto de cima.
3. Uma mensagem por arte: palavra da cena, título em até 2 linhas, apoio em até 2 linhas. O detalhe fica na legenda.
4. Logo inteira, em alta (`marca/logo_ecoplan_hd.png`), embaixo. Fonte da informação em letra pequena.
5. Letras: Montserrat Bold e SemiBold, Open Sans. Manuscrita (Meow Script) só em data festiva.
6. Carrossel: a paisagem da capa continua de um slide para o outro, e cada slide leva uma ideia. O último traz o convite.
7. Cada post tem a sua foto. Nunca repetir foto ou arte (`ferramentas/capas_foto/conferir_repeticao.py`). Nunca dizer que a foto é de cliente ou da Bahia. Apagar marca de outra empresa que apareça.
8. Fatos, fontes, números e legendas continuam os da pauta (`ferramentas/essencial_2027`, c1, c2 e c3).

## Peças e medidas

| Peça | Tamanho | Observação |
|---|---|---|
| arte, slide-N, plano-b_arte | 1080 x 1350 | feed |
| capa | 1080 x 1920 | Reel; o que importa fica no miolo de 1080 x 1440 |
| story, plano-b_story | 1080 x 1920 | topo e pé livres para os botões do Instagram |
| google | 1200 x 900 | sem telefone |

## Para refazer ou mudar uma arte

1. `pip install onnxruntime opencv-python pillow playwright numpy rembg` e o Google Chrome instalado.
2. Baixar o modelo de profundidade (390 MB) para esta pasta: https://github.com/fabio-sim/Depth-Anything-ONNX/releases/download/v2.0.0/depth_anything_v2_vitb.onnx
3. Mudar a palavra, a foto ou o texto em `pauta.py` (os textos de março a dezembro estão em `../essencial_2027/c1.py`, `c2.py` e `c3.py`).
4. `python3 gerar.py 03-22` refaz as peças de um dia; `python3 gerar.py 03` refaz o mês. As fotos são baixadas sozinhas do Pexels e do Unsplash.
5. `python3 textos.py 03` atualiza o texto alternativo e a referência da foto nos `legenda.md`.
6. Olhar cada peça antes de publicar: palavra legível, nada importante coberto, nenhuma marca de terceiro.

Ajustes por post em `pauta.py`: `m` (encaixe: `ceu`, `dentro`, `chao`), `q` (corte: `fx`, `fy`, `z`, `alvo` = altura do horizonte), `ky` (altura das letras), `oc` (quanto a frente pode cobrir), `luz` (exposição, contraste, cor), `cor` (`branco`, `verde`, `ouro`). Com `_story`, `_google` ou `_capa` no fim, o ajuste vale só para aquela peça.

## Janeiro e fevereiro

As imagens novas têm `-v27` no nome (por exemplo `arte-v27.jpg`), porque as anteriores já estavam no Metricool. De março em diante os nomes são os de sempre (`arte.jpg`, `slide-1.jpg`, `story.jpg`, `google.jpg`, `capa.jpg`).
