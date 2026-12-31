# Artes em nível de campanha (30/12/2026)

Pedido do dono da conta em 30/12/2026, com duas artes de felicitação da Ecoplan como referência: "Tente elevar nosso nível de artes também no Instagram". **Situação: aprovadas em 30/12/2026.** Foram as amostras que deram origem ao padrão de 2027; o gerador do padrão é o de `ferramentas/campanha_2027/`. Esta pasta guarda só como as amostras foram feitas (o número de folhas em 3D do Ano Novo, os recortes à mão).

## O que as referências têm

1. Uma cena só, fotográfica, na tela inteira, com luz de sol baixo. Sem bloco verde chapado, cartão, lista nem faixa atrás do título.
2. A letra faz parte da cena: fica atrás da planta, do pivô ou do silo, ou de pé no chão da lavoura.
3. Profundidade: algo perto, o assunto no meio e o horizonte ao fundo.
4. Uma mensagem por arte. O detalhe (quem, como, onde) vai para a legenda.
5. Logo grande, inteira e nítida: `marca/logo_ecoplan_hd.png`.

As letras e as cores continuam as do Essencial (Montserrat Bold e Open Sans). Só data festiva usa letra manuscrita, em uma palavra (Meow Script, em `marca/fontes/`).

## Peças prontas

| Data | Peça | Arquivo |
|---|---|---|
| 01/01 | Feliz 2027, feed, Story e Google (terceira versão, de 31/12; as duas primeiras não foram publicadas) | 2027/01/2027-01-01_plantar-e-acreditar/arte-v3112b.jpg, story-v3112b.jpg e google-v3112b.jpg; gerador em `ano_novo_2027/` |
| 31/01, 26/05, 28/07, 12/10 e 24/12 | Datas especiais do ano: Engenheiro Ambiental, Barreiras, Agricultor, Engenheiro Agrônomo e Natal | na pasta de cada data; gerador em `datas_2027/` |
| 08/01 | ANA, uso da água até 31/01 | 2027/01/2027-01-13_ana-declaracao-uso-da-agua/arte-v3012.jpg |
| 14/01 | Ibama, RAPP abre em 1º/02 | 2027/01/2027-01-25_ibama-rapp/arte-v3012.jpg |
| 20/01 | Algodão, semeadura até 10/02 | 2027/01/2027-01-19_algodao-semeadura/arte-v3012.jpg |

Os fatos e as fontes são os mesmos das artes que já estavam agendadas. Tela editável: https://claude.ai/artifact/H83DDvA1xKuwpJnDTfpnv7

## Para mudar um texto ou uma data

As camadas prontas estão em `arte/`: o fundo, o recorte da frente (`_frente.webp`) e, entre os dois, o texto no HTML. Mude o texto e rode `python3 foto.py ana 1350` (ou `ano_story 1920`). Com `2` no fim, sai com 2160 px, para WhatsApp.

## Para fazer uma cena nova

1. Escolher uma foto real de alto padrão, na vertical ou com mais de 4000 px, com céu limpo atrás do assunto. Conferir com `ferramentas/capas_foto/conferir_repeticao.py`.
2. Recortar o assunto da frente: `pivo.py` (estrutura escura contra o céu), `silos.py` (modelo do céu e polígonos, com lavoura de outra foto na frente) ou `algodao_mask.py` e `algodao.py` (rembg).
3. Apagar marca de outra empresa que apareça na foto.
4. Pôr o número ou a palavra entre o fundo e o recorte.
5. Número de folhas em 3D: `num3d.py` (Blender pelo pip, `bpy`), cerca de 8 minutos em 2160 px, e depois `cena2027.py feed` e `cena2027.py story`.

Os programas usam as pastas `alta/` (fotos, por `baixar_fotos.py`), `fontes/` e `arte/` e esperam ser rodados de dentro desta pasta. Os que gravam `_frente.png` precisam da conversão para `.webp` antes do `foto.py`.
