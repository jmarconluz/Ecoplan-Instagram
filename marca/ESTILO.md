# Estilo das artes da Ecoplan (Instagram @ecoplanbarreiras)

Referência para a programação automática e para qualquer conversa que faça arte da Ecoplan.

**Padrão em vigor desde 30/12/2026, para todo o ano de 2027: nível de campanha.** Decisão do dono da conta em 30/12/2026: "Vamos estabelecer um novo padrão de posts no Instagram. Com isso podemos estabelecer um novo padrão para 2027. Refaça as artes que tinha feito". Vale para tudo o que sai no Instagram e no Google: feed, carrossel, Story, capa de Reel, data especial e notícia das 18:00.

O Essencial (Modelo 1, de 21/12/2026) continua sendo o padrão dos laudos, documentos, apresentações e site, e dele vêm as letras e as cores desta página. No Instagram, o desenho dos posts passa a ser o de 2027.

Situação em 31/12/2026: o dono da conta disse "Sim" à troca do texto das duas tarefas agendadas do Instagram (a diária das 07:12, que faz a notícia das 18:00, e a semanal de quinta, 22h05), que foi escrito antes desta decisão e ainda descreve o desenho antigo (Poppins, fundo #0D3E2B ou #0C3D2A, verde-limão #B7DE47 ou #B7DE4F, curvas de nível, cartão ao lado, faixa atrás do título, ilustração por código, alternância de foto e arte). O texto de cada tarefa só pode ser mudado na conversa dela ou pelo dono da conta, na página da tarefa. As trocas estão prontas em `ferramentas/campanha_2027/TAREFAS.md`.

## Padrão 2027: nível de campanha

O que faz a arte ser do padrão:

1. **Uma foto real de alto padrão na tela inteira.** Sem bloco verde chapado, cartão, ícone, desenho, moldura ou faixa atrás do título.
2. **Uma palavra ou um número gigante faz parte da cena:** atrás do horizonte, da árvore ou da máquina (`ceu`), no meio da lavoura ou da mata (`dentro`) ou pintado no talhão visto de cima (`chao`). É o assunto em uma palavra: ITR, DIVISA, ÁGUA, PRAZO, 100 m, +900. Até 10 letras por linha, em uma ou duas linhas.
3. **Uma mensagem por arte:** a palavra da cena, um título de até 2 linhas e um apoio de até 2 linhas. O detalhe vai para a legenda.
4. **Logo grande, inteira e nítida, embaixo:** `marca/logo_ecoplan_hd.png`. Nada de logo pequena no canto nem repetida no alto.
5. **Letras:** Montserrat Bold e SemiBold, Open Sans. Letra manuscrita (Meow Script) só em data festiva, em uma palavra.
   - **Data festiva tem mensagem de desejo, não frase de efeito.** Em 31/12/2026 o dono da conta reprovou o Ano Novo com "Plantar é acreditar no amanhã": "Não gostei da mensagem. Do ano passado era uma arte mais bem trabalhada e a mensagem excelente". A mensagem fala com "você e sua família", traz valores em letra grande (fé, paz, saúde, união, fartura) e a ideia de semear e colher, e a Ecoplan assina. A cena tem mais camadas: céu, letra gigante que some na luz do horizonte, pessoa do campo de costas (sem rosto, marca ou personagem na roupa), lavoura e folhas desfocadas perto da câmera. O número ou a palavra pode ser em letra com serifa. Modelos: `ferramentas/nivel_campanha/ano_novo_2027/` e `ferramentas/nivel_campanha/datas_2027/` (Engenheiro Ambiental, Barreiras, Agricultor, Engenheiro Agrônomo e Natal). Nestas peças, a mensagem pode passar de 2 linhas.
6. **Carrossel:** a paisagem da capa continua de um slide para o outro, cada slide com uma ideia; o último traz o convite.
7. **Story e capa de Reel:** a mesma cena refeita na vertical, com o topo e o pé livres para os botões do aplicativo.
8. **Google (1200 × 900):** a mesma cena na horizontal, sem telefone. No celular, o Google corta a imagem em 16:9: palavra, título, apoio e logo ficam entre y = 128 e y = 772. O gerador já respeita essa faixa desde 31/12/2026.
9. **Fonte** em letra pequena no pé, só para lei, norma ou dado oficial.

Como fazer:

- Peça da pauta de 2027: `ferramentas/campanha_2027/gerar.py`. Os textos ficam em `ferramentas/essencial_2027/` (c1, c2 e c3) e a palavra, a foto e o encaixe em `ferramentas/campanha_2027/pauta.py`.
- Peça avulsa (notícia das 18:00, data especial, aviso): `ferramentas/campanha_2027/avulsa.py`, a partir de um arquivo JSON com a palavra, o título, o apoio, a foto e a fonte.
- Foto nova: `ferramentas/campanha_2027/procura_foto.py` mostra folhas de miniaturas, com o número em cada foto e fundo vermelho nas já usadas.
- O passo a passo, com o que instalar, está no `README.md` da pasta.

Antes de publicar, abra cada peça e confira: a palavra se lê de longe e nada muda o sentido dela (um E coberto no pé vira F); o assunto da foto não está cortado; não há marca, placa ou rosto; o título não encosta na palavra; ortografia, datas e números iguais aos da fonte.

## Grandes contas do agro: o que trazer para cá (pesquisa de 31/12/2026)

Pedido do dono da conta em 31/12/2026: "Procure ver as artes de outras grandes contas do agro negócio do mundo e do Brasil para ver o que elas postaram hoje. Assim podemos aprimorar a arte do nosso Instagram também". O Instagram só abre com login; as peças foram vistas no YouTube das mesmas marcas, pela capa e pelo texto (os vídeos não tocaram no navegador usado).

- [John Deere Índia](https://www.youtube.com/watch?v=IBpret1vIeA): 2027 gigante no pôr do sol, com fotos de família dentro dos números.
- [Mahindra](https://www.youtube.com/shorts/K7NmTe1f6yE): pessoa com o uniforme da marca, desejando feliz ano.
- [Crumpler, EUA](https://www.youtube.com/shorts/6aZMd4T1hEc): 2027 montado no campo com os próprios tubos.
- [Lovol, China](https://www.youtube.com/shorts/z1KniAOuS1E): pneu do trator na neve e uma frase curta.
- [Coopercam](https://www.youtube.com/watch?v=6ywm4USmXHg): produtor sorrindo no cafezal.
- [Fazendas CB4](https://www.youtube.com/shorts/C0YlhT_HJsE): gado de verdade e uma frase de efeito curta; a mais vista das brasileiras achadas (2,9 mil).

O que vale para a Ecoplan:

1. **Movimento.** Essas contas fizeram vídeo curto para a data. A pesquisa foi no YouTube, que só tem vídeo: não prova que no Instagram elas deixem de usar imagem. No perfil da Ecoplan, de 03/11 a 30/12/2026, os 6 Reels alcançaram em média 32 pessoas (metade deles, até 23) e os 34 posts de imagem e carrossel, 22 (Metricool, 31/12/2026); a amostra é pequena. Em data especial, além da imagem do feed, faça a mesma arte em movimento, de 8 a 10 segundos, para o Story: título e logo no primeiro segundo, sem som. Modelo em `ferramentas/nivel_campanha/ano_novo_2027/video/`. Situação: o dono da conta aprovou a do Ano Novo em 31/12/2026 e mandou publicar no mesmo dia. Nas próximas datas especiais, faça também o Story em vídeo e mostre a ele antes.
2. **Gente do campo na cena,** também nos posts de serviço, quando o assunto permitir: de costas, de lado, mãos ou silhueta, sem rosto identificável em foto de banco. Rosto, só o do dono da conta ou da equipe, em foto ou vídeo que ele mandar.
3. **O próprio serviço vira a cena:** palavra ou número feito de marcos, estacas, linhas de plantio ou trilha no talhão, sobre foto real.
4. **Frase curta,** uma ideia por peça.

Serve de referência de nível, não de modelo para copiar: não repetir arte, cena, frase nem personagem dessas contas.

## Formatos

- Feed: 1080 × 1350 px, em JPEG. Pode ser imagem única ou carrossel de até 5 slides, com capa, 3 slides de conteúdo e fechamento com a chamada.
- Google: 1200 × 900 px, em JPEG.
- Story: 1080 × 1920 px. Reforça o post do dia, com a cena refeita na vertical e a frase própria do Story.
- Reel: só quando houver vídeo de verdade; a capa vai em JPEG.
- Reel, abertura: a pergunta ou a frase principal aparece desde o primeiro quadro, sem tela vazia nem abertura só com a logo. Nos Reels de novembro, de 73% a 90% do público saiu nos 3 primeiros segundos e o tempo médio assistido ficou entre 2 e 4 segundos (dados do Metricool, conferidos em 02/12/2026).

## Cores e letras

As mesmas dos laudos, dos documentos, das apresentações e do site:

- Letras: títulos em Montserrat Bold; texto, legendas da arte e rodapé em Open Sans. Sem Poppins, sem Montserrat ExtraBold e sem letra pesada. Os arquivos das fontes (licença SIL Open Font License) estão em `marca/fontes/`.
- Verdes da logo:
  - verde profundo #003D1C: fundo escuro de post e de capa, com letra branca;
  - verde escuro #005C2A: faixa de título, número grande e título sobre fundo claro;
  - verde Ecoplan #007A38: etiqueta em letras espaçadas (como "RESERVA LEGAL" ou "NOTÍCIA DO OESTE") e destaques;
  - verde folha #4CBD38: só filete, marcador de lista e gráfico, nunca texto;
  - verde claro #EAF5EC: fundo claro de post e de caixa.
- Texto corrido sobre fundo claro em #222222; nota e fonte dos dados em cinza #5C6660; linhas finas em cinza #D7E0DA.
- Sem verde-limão (#B7DE47 e parecidos) e sem faixa colorida atrás de linha de título. O destaque do título é o filete verde folha acima dele ou a etiqueta em letras espaçadas.
- Até 30/12/2026, o Instagram usava os quatro tipos de arte do Essencial, abaixo (`marca/essencial/`). Em 2027 eles não são mais usados no Instagram nem no Google:
  1. Serviço: fundo verde profundo, logo no alto, filete verde folha, título branco e uma linha de apoio (`post_1_servico_1080x1350.png`).
  2. Dado: fundo verde claro, etiqueta, um número grande em verde escuro, a frase que o explica e a fonte no rodapé (`post_2_dado_1080x1350.png`).
  3. Foto: foto real limpa, com a transição para o verde profundo embaixo, etiqueta e título branco (`post_3_foto_1080x1350.png`; no exemplo, um desenho no lugar da foto).
  4. Lista: faixa verde escura com o título e, no branco, os itens com marcador verde folha (`post_4_lista_1080x1350.png`).
- Nas letras da cena: branco levemente quente ou, em céu muito claro, o verde profundo. No número da lista dos carrosséis, verde claro #9BE08A sobre o fundo escurecido.
- A logo vai sem fundo, integrada à arte (`marca/logo_ecoplan_hd.png`), com área livre em volta.

## Imagem

- Em 2027 todas as capas são foto com a palavra na cena, no serviço e na notícia. A alternância de capa com foto e capa em arte, pedida pelo dono da conta em 02/12/2026, valia para o desenho anterior e não se aplica ao padrão 2027, que junta as duas coisas na mesma peça (mudança avisada a ele na entrega do padrão). Se ele pedir a alternância de volta, vale o pedido.
- Os geradores `ferramentas/capas_foto/capas.py` e `ferramentas/essencial_2027/render.py` são de desenhos anteriores: não usar para arte nova.
- Foto real só de alto padrão, no nível das fotos do site da Ecoplan, com licença que dispensa crédito (Unsplash, Pexels ou Wikimedia em domínio público/CC0). Não se cita a fonte da foto. Nunca dizer nem sugerir que a foto é de cliente, da Bahia ou da notícia. Pessoas identificáveis não entram.
- Os slides internos, os Stories e as notícias também saem em foto, no padrão 2027. Desenho só quando ele explica algo que a foto não mostra (por exemplo, duas áreas sobrepostas), em traço fino por cima da própria foto.
- Não entra figura pública, marca de outra empresa nem personagem.
- Nunca repita arte, cena ou imagem já usada. Compare cada arte nova com todas as imagens deste ramo, por hash perceptivo (dHash) e também a olho. Para foto, use ferramentas/capas_foto/conferir_repeticao.py <pasta das fotos candidatas> (SIFT: acima de ~100 pontos em comum é foto já usada, mesmo recortada).

## Logo

- Use marca/logo_ecoplan_hd.png, em alta e com fundo transparente, embaixo e sem fundo branco. A marca/logo_ecoplan.png é a versão pequena.

## Texto

- Vocabulário formal e simples. Frases curtas.
- A fonte vai no rodapé só para lei, norma ou dado oficial.
- Contato (regra do dono da conta de 10/12/2026, confirmada em 12/12/2026; substitui a de 02/12/2026, de telefone em todo post): o telefone e o WhatsApp não vão em todo post, só em alguns (comunicados, como o de recesso, e um post de serviço de vez em quando). Sem telefone, a chamada é curta: "Fale com a Ecoplan pelo direct ou pelo link do perfil." Quando o contato aparecer, o fixo (77) 3611-2464 vem antes do WhatsApp (77) 99971-4185; nunca o WhatsApp sozinho nem antes do fixo.
- Pedido de comentário (regra do dono da conta de 10/12/2026: "Não gosto quando é feito aquelas postagens que pedem comentários. Podemos deixar até de vez em quando uma, uma vez por mês, mas seguido fica chato."): "Comente <PALAVRA>" e pergunta para os comentários, na legenda ou na arte, no máximo em um post por mês. Antes de usar, conferir nas legendas do mês se já houve um.
- Mudanças de 03/12/2026 ("pode as três", depois da revisão com os dados do Metricool):
  - Horário: o post de serviço sai às 10:00, com o par no Google no mesmo horário (os seguidores estão mais ativos das 10h às 12h e às 18h); Story às 12:00 e notícia às 18:00; datas especiais continuam às 08:30.
  - Chamada do post de serviço (teste): a linha "Envie este post para quem precisa." (em Reel, "Envie este vídeo para quem precisa."), no lugar da pergunta para os comentários. Data especial e comunicado não levam essa linha. O "Comente <PALAVRA>" e a pergunta seguem a regra de 10/12/2026, acima.
  - Música nos Reels: o dono da conta pediu música, mas reprovou no mesmo dia a trilha gerada por código (ferramentas/trilha/trilha.py: não usar). Até a música ser definida, os Reels saem sem som; não embuta trilha nenhuma. O catálogo de áudio do Instagram pelo Metricool está fora: ele exige o Instagram conectado pelo Facebook, e o dono da conta decidiu em 03/12/2026 que a Ecoplan não terá Facebook (não sugerir de novo; não enviar audioConfiguration). Música só entra se ele mandar o arquivo de uma faixa escolhida por ele, com licença para uso comercial. Nunca usar música de Spotify ou de outro serviço de uso pessoal, nem música comercial sem licença.
  - Arte, nas peças que levarem contato (fechamento do carrossel, Story e fim do Reel): rótulo "Telefone" com (77) 3611-2464 e, depois dele, rótulo "WhatsApp" com (77) 99971-4185; números em Montserrat Bold branco e rótulos em Open Sans, em verde bem claro.
  - No Google (Perfil da Empresa) continua sem telefone.
- Em consultoria imobiliária, inclua "CRECI-BA nº 35545 – Juliano Marcon da Luz". Nunca use a palavra "corretagem".
- Nunca marque o rótulo "Conteúdo de IA": isAiGenerated sempre false em todo post, Reel e Story, no Instagram e no Google, inclusive nos que já estão programados (pedido do dono da conta em 30/11/2026, para sempre).

## Palavras-chave

- Use as palavras-chave de marca/PALAVRAS-CHAVE.md: 1 ou 2 termos do serviço do dia, de forma natural, na primeira frase da legenda, no texto alternativo e no texto do Google. Nos posts do ECOKMZ, sempre "análise de fazendas".

## Link direto do ECOKMZ (regra de 03/12/2026)

- Toda peça sobre o ECOKMZ leva o endereço direto da ferramenta: ecoplanambiental.com.br/#enviar-kml (seção de envio do KML no site oficial; a apresentação fica em /#avaliacao).
- Legenda de post e de Reel: parágrafo próprio "Acesse a ferramenta direto no site:" e, na linha de baixo, o endereço. Story: quadro verde-claro "Envie o KML direto no site" com o endereço, acima dos telefones. Google: a linha com o endereço completo (https://www.…), sem telefone.
- Link de legenda não é clicável no Instagram e figurinha de link no Story só existe na publicação manual (por notificação); os Stories seguem automáticos, com o endereço na arte.
- Os telefones seguem a regra de contato de 10/12/2026 (seção Texto): não vão em toda peça; quando forem, fixo antes do WhatsApp.
