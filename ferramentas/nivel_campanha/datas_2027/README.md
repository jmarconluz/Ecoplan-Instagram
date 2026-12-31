# Datas especiais de 2027 (31/12/2026)

Refeitas com o "Sim" do dono da conta, no nível da arte de Ano Novo que ele mandou como referência (`marca/ESTILO.md`, item 5): cena própria, letra gigante dentro da cena, palavra manuscrita, valores em letra grande, mensagem dirigida a "você e sua família" e logo grande.

| Código | Data | Cena | Fotos (não repetir) |
|---|---|---|---|
| `amb` | 31/01, Dia do Engenheiro Ambiental | rio cortando a mata até o amanhecer | Pexels 40600589 e 13169763 |
| `bar` | 26/05, Barreiras, 136 anos | o 136 em ouro erguido na terra preparada, com sombra comprida | Pexels 12635776 |
| `agr` | 28/07, Dia do Agricultor | silhueta do agricultor de onde nasce a lavoura | Pexels 32601600 e 1905054; Unsplash 1586771107445 |
| `agn` | 12/10, Dia do Engenheiro Agrônomo | palavra gigante atrás da mata e agrônomo de costas | Unsplash 1782768752540; Pexels 9118920 |
| `nat` | 24/12, Natal | árvore do campo com luzes e caminho de lanternas | Pexels 1128122 |

## Como refazer ou mudar

1. `bash baixar.sh` (fotos e fontes). Para `agn`, rodar antes `python3 agn_campo.py` (tira o prédio do fundo).
2. `python3 agr.py feed 2` monta a cena em `arte/agr_feed.png`; o mesmo com `story` e `google`. `1` no fim é rascunho.
3. `python3 foto.py 2 agr_feed agr_story agr_google` põe o texto, que está em `arte/agr_*.html`.
4. `python3 fecha.py agr` grava as medidas do Metricool em `final/`.

Os recortes (`*.npz`) já vão prontos; `agr_masc.py`, `nat_masc.py` e `agn_masc.py` mostram como foram feitos (o último usa o BiRefNet, em `modelos/`). `kit.py` tem as funções comuns: céu, letra que some na luz, brilho do sol, contorno de luz, estrela e acabamento.

## Cuidados

- No Story, nada importante acima de y=250 nem abaixo de y=1600. No Google, tudo entre y=128 e y=772 (corte 16:9 do celular).
- A letra coberta pelo assunto tem de continuar legível: o L de AGRICULTOR sumia atrás do chapéu e virava I.
- Pessoa sem rosto identificável, sem marca na roupa. Fundo genérico: não dizer que é a Bahia nem um cliente.
- Trocas que dependem do dono da conta: foto dele em campo (`agn`) e foto da cidade (`bar`).
