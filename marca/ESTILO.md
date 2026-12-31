# Estilo das artes da Ecoplan (Instagram @ecoplanbarreiras)

Referência para a programação automática e para qualquer conversa que faça arte da Ecoplan.

**Padrão em vigor desde 21/12/2026: Modelo 1, Essencial** (decisão do dono da conta: "Em tudo", o que inclui o Instagram e o Google). Toda arte nova segue as peças de referência de `marca/essencial/` (abra as quatro antes de desenhar) e a seção "Cores e letras" abaixo. O que já estava agendado em 21/12/2026 fica como está e não se refaz.

Situação em 25/12/2026: o texto das tarefas agendadas do Instagram foi escrito antes de 21/12/2026 e ainda resume o estilo anterior (Poppins, fundo #0D3E2B e verde-limão #B7DE47); só o dono da conta troca esse texto. As peças de dezembro de 2026 a fevereiro de 2027 deste ramo e os programas de `ferramentas/` também são do estilo anterior: servem de referência de composição e de conteúdo, não de cores nem de letras.

Desde 30/12/2026: as peças de março a dezembro de 2027 já estão no Essencial. Arte nova sai do gerador `ferramentas/essencial_2027/` (leia o README da pasta), que tem as letras, as cores, os desenhos e os modelos de carrossel, imagem única, capa de Reel, Story e Google.

## Nível de campanha (em teste desde 30/12/2026)

O dono da conta mandou duas artes de felicitação como referência de qualidade e pediu: "Tente elevar nosso nível de artes também no Instagram". Há cinco amostras prontas, à espera do sim dele: Ano Novo (feed e Story), ANA, RAPP e algodão. Receita, camadas e gerador em `ferramentas/nivel_campanha/README.md`. Enquanto ele não responder, vale o Essencial e nada agendado é trocado.

## Formatos

- Feed: 1080 × 1350 px, em JPEG. Pode ser imagem única ou carrossel de até 5 slides, com capa, 3 slides de conteúdo e fechamento com a chamada.
- Story: 1080 × 1920 px. Reforça o post do dia com outra composição, sem repetir a arte do feed.
- Reel: só quando houver vídeo de verdade; a capa vai em JPEG.
- Reel, abertura: a pergunta ou a frase principal aparece desde o primeiro quadro, sem tela vazia nem abertura só com a logo. Nos Reels de novembro, de 73% a 90% do público saiu nos 3 primeiros segundos e o tempo médio assistido ficou entre 2 e 4 segundos (dados do Metricool, conferidos em 02/12/2026).

## Cores e letras

Padrão Essencial (o mesmo dos laudos, dos documentos, das apresentações e do site):

- Letras: títulos em Montserrat Bold; texto, legendas da arte e rodapé em Open Sans. Sem Poppins, sem Montserrat ExtraBold e sem letra pesada. Os arquivos das fontes (licença SIL Open Font License) estão em `marca/fontes/`.
- Verdes da logo:
  - verde profundo #003D1C: fundo escuro de post e de capa, com letra branca;
  - verde escuro #005C2A: faixa de título, número grande e título sobre fundo claro;
  - verde Ecoplan #007A38: etiqueta em letras espaçadas (como "RESERVA LEGAL" ou "NOTÍCIA DO OESTE") e destaques;
  - verde folha #4CBD38: só filete, marcador de lista e gráfico, nunca texto;
  - verde claro #EAF5EC: fundo claro de post e de caixa.
- Texto corrido sobre fundo claro em #222222; nota e fonte dos dados em cinza #5C6660; linhas finas em cinza #D7E0DA.
- Sem verde-limão (#B7DE47 e parecidos) e sem faixa colorida atrás de linha de título. O destaque do título é o filete verde folha acima dele ou a etiqueta em letras espaçadas.
- Quatro tipos de arte, para alternar sem repetir o desenho (`marca/essencial/`):
  1. Serviço: fundo verde profundo, logo no alto, filete verde folha, título branco e uma linha de apoio (`post_1_servico_1080x1350.png`).
  2. Dado: fundo verde claro, etiqueta, um número grande em verde escuro, a frase que o explica e a fonte no rodapé (`post_2_dado_1080x1350.png`).
  3. Foto: foto real limpa, com a transição para o verde profundo embaixo, etiqueta e título branco (`post_3_foto_1080x1350.png`; no exemplo, um desenho no lugar da foto).
  4. Lista: faixa verde escura com o título e, no branco, os itens com marcador verde folha (`post_4_lista_1080x1350.png`).
- A logo vai sem fundo, integrada à arte (`marca/logo_ecoplan.png`), com largura mínima de 120 px e área livre em volta.

## Imagem

- Alternância foto e arte no feed (pedido do dono da conta em 02/12/2026, para sempre): o post de serviço (às 10:00 desde 03/12/2026) sai com capa em foto real e a notícia das 18:00 sai em arte, para o feed alternar foto e arte como sempre foi. As peças refeitas pelo Gemini ficam como estão. Datas especiais seguem a peça aprovada.
- Capa com foto: a foto ocupa a parte de cima, limpa, só com o selo; o título entra na faixa de transição para o verde profundo (#003D1C), com o texto de apoio e a logo embaixo, como no tipo 3 do Essencial. O gerador ferramentas/capas_foto/capas.py é do estilo anterior (Poppins e verde-limão): quem o usar troca as letras e as cores pelas desta página (foto com no máximo 1,2× de ampliação, para não perder nitidez). Nos Reels, a mesma capa em 1080 × 1920.
- Foto real só de alto padrão, no nível das fotos do site da Ecoplan, com licença que dispensa crédito (Unsplash, Pexels ou Wikimedia em domínio público/CC0). Não se cita a fonte da foto. Nunca dizer nem sugerir que a foto é de cliente, da Bahia ou da notícia. Pessoas identificáveis não entram.
- Os slides internos, os Stories e as notícias seguem em ilustração própria, desenhada para a peça: lavoura, pivô, sede, silos, cerca, vereda, cerrado e outros elementos do Oeste.
- Não entra figura pública, marca de outra empresa nem personagem.
- Nunca repita arte, cena ou imagem já usada. Compare cada arte nova com todas as imagens deste ramo, por hash perceptivo (dHash) e também a olho. Para foto, use ferramentas/capas_foto/conferir_repeticao.py <pasta das fotos candidatas> (SIFT: acima de ~100 pontos em comum é foto já usada, mesmo recortada).

## Logo

- Use marca/logo_ecoplan.png, que tem fundo transparente. A logo vai no canto inferior direito, sem fundo branco.

## Texto

- Vocabulário formal e simples. Frases curtas.
- A fonte vai no rodapé só para lei, norma ou dado oficial.
- Contato (regra do dono da conta de 10/12/2026, confirmada em 12/12/2026; substitui a de 02/12/2026, de telefone em todo post): o telefone e o WhatsApp não vão em todo post, só em alguns (comunicados, como o de recesso, e um post de serviço de vez em quando). Sem telefone, a chamada é curta: "Fale com a Ecoplan pelo direct ou pelo link do perfil." Quando o contato aparecer, o fixo (77) 3611-2464 vem antes do WhatsApp (77) 99971-4185; nunca o WhatsApp sozinho nem antes do fixo.
- Pedido de comentário (regra do dono da conta de 10/12/2026: "Não gosto quando é feito aquelas postagens que pedem comentários. Podemos deixar até de vez em quando uma, uma vez por mês, mas seguido fica chato."): "Comente <PALAVRA>" e pergunta para os comentários, na legenda ou na arte, no máximo em um post por mês. Antes de usar, conferir nas legendas do mês se já houve um.
- Mudanças de 03/12/2026 ("pode as três", depois da revisão com os dados do Metricool):
  - Horário: o post de serviço sai às 10:00, com o par no Google no mesmo horário (os seguidores estão mais ativos das 10h às 12h e às 18h); Story às 12:00 e notícia às 18:00; datas especiais continuam às 08:30.
  - Chamada do post de serviço (teste): a linha "Envie este post para quem precisa." (em Reel, "Envie este vídeo para quem precisa."), no lugar da pergunta para os comentários. Data especial e comunicado não levam essa linha. O "Comente <PALAVRA>" e a pergunta seguem a regra de 10/12/2026, acima.
  - Música nos Reels: o dono da conta pediu música, mas reprovou no mesmo dia a trilha gerada por código (ferramentas/trilha/trilha.py: não usar). Até a música ser definida, os Reels saem sem som; não embuta trilha nenhuma. O catálogo de áudio do Instagram pelo Metricool está fora: ele exige o Instagram conectado pelo Facebook, e o dono da conta decidiu em 03/12/2026 que a Ecoplan não terá Facebook (não sugerir de novo; não enviar audioConfiguration). Música só entra se ele mandar o arquivo de uma faixa escolhida por ele, com licença para uso comercial. Nunca usar música de Spotify ou de outro serviço de uso pessoal, nem música comercial sem licença.
  - Arte, nas peças que levarem contato (fechamento do carrossel, Story e fim do Reel): rótulo "Telefone" com (77) 3611-2464 e, embaixo, rótulo "WhatsApp" com (77) 99971-4185; números em Montserrat Bold branco e rótulos em Open Sans, na cor #DDEBE1 sobre o verde profundo.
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
