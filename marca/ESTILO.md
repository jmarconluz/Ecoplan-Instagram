# Estilo das artes da Ecoplan (Instagram @ecoplanbarreiras)

Referência para a programação automática. As artes novas seguem o padrão das peças de dezembro de 2026 e janeiro de 2027 deste ramo. Antes de desenhar, abra 2 ou 3 delas: por exemplo, 2027/01/2027-01-25_ibama-rapp e 2027/01/2027-01-10_ccir.

## Formatos

- Feed: 1080 × 1350 px, em JPEG. Pode ser imagem única ou carrossel de até 5 slides, com capa, 3 slides de conteúdo e fechamento com a chamada.
- Story: 1080 × 1920 px. Reforça o post do dia com outra composição, sem repetir a arte do feed.
- Reel: só quando houver vídeo de verdade; a capa vai em JPEG.
- Reel, abertura: a pergunta ou a frase principal aparece desde o primeiro quadro, sem tela vazia nem abertura só com a logo. Nos Reels de novembro, de 73% a 90% do público saiu nos 3 primeiros segundos e o tempo médio assistido ficou entre 2 e 4 segundos (dados do Metricool, conferidos em 02/12/2026).

## Cores e letras

- Fundo verde-escuro: #0D3E2B. Pode levar curvas de nível finas, um pouco mais claras.
- Destaque verde-limão: #B7DE47, com texto verde-escuro por cima. É usado na faixa da segunda linha do título e nas etiquetas, como "AGENDA DO OESTE".
- Título em branco, na fonte Poppins Bold. Corpo em Poppins Medium e Regular.
- A fonte Poppins (licença SIL Open Font License) se baixa de https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/Poppins-Bold.ttf, trocando Bold por Medium ou Regular conforme o peso.
- Datas e números grandes em verde-limão, com a explicação ao lado: veja os slides 2 a 4 das peças de referência.

## Imagem

- Alternância foto e arte no feed (pedido do dono da conta em 02/12/2026, para sempre): o post de serviço (às 10:00 desde 03/12/2026) sai com capa em foto real e a notícia das 18:00 sai em arte, para o feed alternar foto e arte como sempre foi. As peças refeitas pelo Gemini ficam como estão. Datas especiais seguem a peça aprovada.
- Capa com foto: a foto ocupa a parte de cima, limpa, só com o selo; o título entra na faixa de transição para o verde-escuro, com o texto de apoio e a logo embaixo. Gerador: ferramentas/capas_foto/capas.py (foto com no máximo 1,2× de ampliação, para não perder nitidez). Nos Reels, a mesma capa em 1080 × 1920.
- Foto real só de alto padrão, no nível das fotos do site da Ecoplan, com licença que dispensa crédito (Unsplash, Pexels ou Wikimedia em domínio público/CC0). Não se cita a fonte da foto. Nunca dizer nem sugerir que a foto é de cliente, da Bahia ou da notícia. Pessoas identificáveis não entram.
- Os slides internos, os Stories e as notícias seguem em ilustração própria, desenhada para a peça: lavoura, pivô, sede, silos, cerca, vereda, cerrado e outros elementos do Oeste.
- Não entra figura pública, marca de outra empresa nem personagem.
- Nunca repita arte, cena ou imagem já usada. Compare cada arte nova com todas as imagens deste ramo, por hash perceptivo (dHash) e também a olho. Para foto, use ferramentas/capas_foto/conferir_repeticao.py <pasta das fotos candidatas> (SIFT: acima de ~100 pontos em comum é foto já usada, mesmo recortada).

## Logo

- Use marca/logo_ecoplan.png, que tem fundo transparente. A logo vai no canto inferior direito, sem fundo branco.

## Texto

- Vocabulário formal e simples. Frases curtas.
- A fonte vai no rodapé só para lei, norma ou dado oficial.
- Contato, sempre com o telefone fixo do escritório primeiro e o WhatsApp depois (regra permanente do dono da conta, 02/12/2026, para todo post, Reel e Story):
  - Legenda: "Comente <PALAVRA> ou fale com a Ecoplan:" e, em linhas próprias, "Telefone (77) 3611-2464" e "WhatsApp (77) 99971-4185".
- Mudanças de 03/12/2026 ("pode as três", depois da revisão com os dados do Metricool):
  - Horário: o post de serviço sai às 10:00, com o par no Google no mesmo horário (os seguidores estão mais ativos das 10h às 12h e às 18h); Story às 12:00 e notícia às 18:00; datas especiais continuam às 08:30.
  - Chamada do post de serviço (teste): antes do contato, a linha "Envie este post para quem precisa." (em Reel, "Envie este vídeo para quem precisa."), no lugar da pergunta para os comentários; "Comente <PALAVRA>" continua. Data especial e comunicado não levam essa linha; a notícia das 18:00 segue com a pergunta, para comparar.
  - Música nos Reels: o dono da conta pediu música, mas reprovou no mesmo dia a trilha gerada por código (ferramentas/trilha/trilha.py: não usar). Até a música ser definida, os Reels saem sem som; não embuta trilha nenhuma. O catálogo de áudio do Instagram pelo Metricool está fora: ele exige o Instagram conectado pelo Facebook, e o dono da conta decidiu em 03/12/2026 que a Ecoplan não terá Facebook (não sugerir de novo; não enviar audioConfiguration). Música só entra se ele mandar o arquivo de uma faixa escolhida por ele, com licença para uso comercial. Nunca usar música de Spotify ou de outro serviço de uso pessoal, nem música comercial sem licença.
  - Arte (fechamento do carrossel, Story e fim do Reel): rótulo "Telefone" com (77) 3611-2464 e, embaixo, rótulo "WhatsApp" com (77) 99971-4185; números em Poppins Bold branco, rótulos em #B7DE47.
  - Nunca o WhatsApp sozinho nem antes do fixo. No Google (Perfil da Empresa) continua sem telefone.
- Em consultoria imobiliária, inclua "CRECI-BA nº 35545 – Juliano Marcon da Luz". Nunca use a palavra "corretagem".
- Nunca marque o rótulo "Conteúdo de IA": isAiGenerated sempre false em todo post, Reel e Story, no Instagram e no Google, inclusive nos que já estão programados (pedido do dono da conta em 30/11/2026, para sempre).

## Palavras-chave

- Use as palavras-chave de marca/PALAVRAS-CHAVE.md: 1 ou 2 termos do serviço do dia, de forma natural, na primeira frase da legenda, no texto alternativo e no texto do Google. Nos posts do ECOKMZ, sempre "análise de fazendas".

## Link direto do ECOKMZ (regra de 03/12/2026)

- Toda peça sobre o ECOKMZ leva o endereço direto da ferramenta: ecoplanambiental.com.br/#enviar-kml (seção de envio do KML no site oficial; a apresentação fica em /#avaliacao).
- Legenda de post e de Reel: parágrafo próprio "Acesse a ferramenta direto no site:" e, na linha de baixo, o endereço. Story: quadro verde-claro "Envie o KML direto no site" com o endereço, acima dos telefones. Google: a linha com o endereço completo (https://www.…), sem telefone.
- Link de legenda não é clicável no Instagram e figurinha de link no Story só existe na publicação manual (por notificação); os Stories seguem automáticos, com o endereço na arte.
- Os telefones continuam em todas as peças, na ordem de sempre (fixo, depois WhatsApp).
