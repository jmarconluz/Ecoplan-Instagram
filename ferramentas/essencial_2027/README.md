# Textos de março a dezembro de 2027 (e o desenho anterior, no padrão Essencial)

**Desde 30/12/2026 as artes saem de `../campanha_2027/` (padrão 2027).** Desta pasta continuam valendo os textos (`c1.py`, `c2.py`, `c3.py`), as legendas (`legendas.py`) e a lista `base.py`. O `render.py` e o `desenhos.py` são do desenho anterior: não rodar, porque eles gravam por cima das artes novas.

Feito em 30/12/2026, a pedido do dono da conta. Cada post tem a pasta dele em 2027/mês, com as artes do feed, o Story, a imagem do Google e o legenda.md.

- Textos: `c1.py` (março a maio), `c2.py` (junho a agosto) e `c3.py` (setembro a dezembro). `R` é Reel, `C` é carrossel e `U` é imagem única.
- Reel: `capa.jpg` é a capa do vídeo. `plano-b_arte.jpg` e `plano-b_story.jpg` são para o caso de o vídeo não ser gravado (04/06, 10/06 e 25/11 só funcionam em vídeo).
- Desenhos: `desenhos.py`. Modelos de página: `render.py`. Fotos usadas e onde estão: `fotos.json`.

## Para corrigir uma peça

1. Prepare o gerador novo como diz o README de `../campanha_2027/` (as fotos baixam sozinhas).
2. Mude o texto em `c1.py`, `c2.py` ou `c3.py`. Na peça que espera data, troque o trecho entre colchetes pelo dado confirmado.
3. `python3 ../campanha_2027/gerar.py 06-25` refaz a peça de 25/06. `python3 legendas.py` refaz os arquivos legenda.md; depois dele, rode `python3 ../campanha_2027/textos.py 06` para o texto alternativo das artes novas.

Precisa de Python com Playwright e Pillow e do Google Chrome.

Foto nova: conferir antes com ferramentas/capas_foto/conferir_repeticao.py. As fotos destas peças foram conferidas contra as imagens do ramo em 30/12/2026.
