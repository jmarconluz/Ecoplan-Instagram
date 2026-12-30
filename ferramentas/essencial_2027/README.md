# Artes de março a dezembro de 2027 (padrão Essencial)

Feito em 30/12/2026, a pedido do dono da conta. Cada post tem a pasta dele em 2027/mês, com as artes do feed, o Story, a imagem do Google e o legenda.md.

- Textos: `c1.py` (março a maio), `c2.py` (junho a agosto) e `c3.py` (setembro a dezembro). `R` é Reel, `C` é carrossel e `U` é imagem única.
- Reel: `capa.jpg` é a capa do vídeo. `plano-b_arte.jpg` e `plano-b_story.jpg` são para o caso de o vídeo não ser gravado (04/06, 10/06 e 25/11 só funcionam em vídeo).
- Desenhos: `desenhos.py`. Modelos de página: `render.py`. Fotos usadas e onde estão: `fotos.json`.

## Para corrigir uma peça

1. `python3 baixar_fotos.py` (uma vez; as fotos não ficam no repositório).
2. Mude o texto em `c1.py`, `c2.py` ou `c3.py`. Na peça que espera data, troque o trecho entre colchetes pelo dado confirmado.
3. `python3 render.py 06-25` refaz só a peça de 25/06 (sem data, refaz todas). `python3 legendas.py` refaz os arquivos legenda.md.

Precisa de Python com Playwright e Pillow e do Google Chrome.

Foto nova: conferir antes com ferramentas/capas_foto/conferir_repeticao.py. As fotos destas peças foram conferidas contra as imagens do ramo em 30/12/2026. Capa com foto e capa com arte se alternam: no máximo três seguidas do mesmo tipo.
