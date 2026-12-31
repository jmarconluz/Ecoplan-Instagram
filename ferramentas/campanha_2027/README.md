# Padrão 2027 do Instagram: nível de campanha

Pedido do dono da conta em 30/12/2026: "Vamos estabelecer um novo padrão de posts no Instagram. Com isso podemos estabelecer um novo padrão para 2027. Refaça as artes que tinha feito". É o padrão oficial das artes de 2027, no lugar do visual do Essencial. As regras estão em `marca/ESTILO.md`; aqui está o modo de fazer.

## Regras, em resumo

1. Uma foto real, na tela inteira. Sem bloco verde chapado, cartão, ícone, desenho ou faixa atrás do título.
2. Uma palavra ou um número gigante faz parte da cena: atrás do horizonte, da árvore e da máquina, no meio da lavoura ou pintado no talhão visto de cima.
3. Uma mensagem por arte: palavra da cena, título em até 2 linhas, apoio em até 2 linhas. O detalhe fica na legenda.
4. Logo inteira, em alta (`marca/logo_ecoplan_hd.png`), embaixo. Fonte da informação em letra pequena.
5. Letras: Montserrat Bold e SemiBold, Open Sans. Manuscrita (Meow Script) só em data festiva.
6. Carrossel: a paisagem da capa continua de um slide para o outro, e cada slide leva uma ideia. O último traz o convite.
7. Cada post tem a sua foto. Nunca repetir foto ou arte. Nunca dizer que a foto é de cliente ou da Bahia. Apagar marca de outra empresa e placa que apareçam (lista `LIMPA`, em `cena.py`).
8. Fatos, fontes, números e legendas continuam os da pauta (`../essencial_2027`, c1, c2 e c3).

## Peças e medidas

| Peça | Tamanho | Observação |
|---|---|---|
| arte, slide-N, plano-b_arte | 1080 x 1350 | feed |
| capa | 1080 x 1920 | Reel; o que importa fica no miolo de 1080 x 1440 |
| story, plano-b_story | 1080 x 1920 | topo e pé livres para os botões do Instagram |
| google | 1200 x 900 | sem telefone; palavra, título, apoio e logo entre y = 128 e y = 772, porque o celular corta em 16:9 (função `seg`, em `gerar.py`) |

## Preparar (uma vez por máquina)

1. `pip install --break-system-packages onnxruntime opencv-python-headless pillow playwright numpy`, com o Google Chrome instalado (outro caminho: variável `CHROME`).
2. Baixar o modelo de profundidade (390 MB), que separa a frente do fundo da foto, para esta pasta:
   `curl -L -o depth_anything_v2_vitb.onnx https://github.com/fabio-sim/Depth-Anything-ONNX/releases/download/v2.0.0/depth_anything_v2_vitb.onnx`

As fotos baixam sozinhas do Pexels e do Unsplash para `fotos/`. O modelo e as fotos não vão para o repositório.

## Peça nova, fora da pauta (notícia das 18:00, data especial, aviso)

1. Escolher a foto. Para a notícia das 18:00, comece por `fotos_noticia.md`, com fotos já testadas, por assunto. Para procurar outras: `python3 procura_foto.py perto 31226932 34031020` monta em `busca/` folhas de miniaturas das fotos vizinhas (o mesmo fotógrafo costuma ter o ensaio em números seguidos). O número fica no canto da própria foto; em fundo vermelho, a foto já foi usada. `python3 procura_foto.py grade <números>` mostra as escolhidas maiores. Foto boa: céu limpo atrás do assunto, horizonte claro, sem rosto, sem marca, mais de 3000 px.
2. Escrever `peca.json`:

```json
{"k": "CHUVA", "t": "Título em até 2 linhas", "a": "Apoio em até 2 linhas", "f": "38328340", "m": "ceu",
 "alt": "o que a foto mostra", "st": "", "fonte": "órgão e data"}
```

3. `python3 avulsa.py peca.json saida arte,google` grava `saida/arte.jpg`, `saida/google.jpg` (e `story.jpg`, se `st` tiver texto e a peça for pedida) e `saida/texto_alternativo.json`.
4. Abrir as imagens e conferir. Palavra coberta demais: mudar `ky`, `oc` ou a foto.

## Reel feito com fotos

`python3 reel.py roteiro.json prova.jpg prova` desenha um quadro de cada cena; depois de olhar, `python3 reel.py roteiro.json saida.mp4` gera o vídeo (15 s levam uns 3 minutos). Cada cena é uma foto real com a palavra dentro dela, em aproximação lenta; a palavra e o título já aparecem no primeiro quadro. Sai sem som, com faixa muda. Exemplo: `reel_do_alto.json`, o Reel de 07/02. No cartão final, avisar que as imagens são ilustrativas.

## Refazer ou mudar uma arte da pauta

1. Mudar a palavra, a foto ou o encaixe em `pauta.py` (os textos de março a dezembro estão em `../essencial_2027/c1.py`, `c2.py` e `c3.py`).
2. `python3 gerar.py 03-22` refaz as peças de um dia; `python3 gerar.py 03` refaz o mês; `SO=story,google python3 gerar.py 03-22` refaz só essas peças. Leva uns 6 segundos por imagem.
3. `python3 textos.py 03` atualiza o texto alternativo e a referência da foto nos `legenda.md`.
4. Olhar cada peça antes de publicar: palavra legível, nada importante coberto, nenhuma marca de terceiro.

Ajustes por post: `m` (encaixe: `ceu`, `dentro`, `chao`), `q` (corte: `fx`, `fy`, `z`, `alvo` = altura do horizonte, `pad` = chão prolongado para caber o assunto na vertical), `ky` (altura das letras), `oc` (quanto a frente pode cobrir), `larg` e `tam` (largura e altura das letras), `luz` (exposição, contraste, cor), `fundo` (quanto escurecer atrás das letras), `cor` (`branco`, `verde`, `ouro`). Com `_story`, `_google` ou `_capa` no fim, o ajuste vale só para aquela peça.

Foto nova: conferir antes com `../capas_foto/conferir_repeticao.py <pasta das fotos>` (acima de cerca de 100 pontos em comum é foto já usada).

## Janeiro e fevereiro

As imagens novas têm `-v27` no nome (por exemplo `arte-v27.jpg`), porque as anteriores já estavam no Metricool. De março em diante os nomes são os de sempre (`arte.jpg`, `slide-1.jpg`, `story.jpg`, `google.jpg`, `capa.jpg`).
