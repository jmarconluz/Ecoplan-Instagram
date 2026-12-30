# -*- coding: utf-8 -*-
# Conteúdo das artes: junho a agosto de 2027
from base import *

C("06-01","alerta-nem-sempre-e-desmate","alerta","Alerta de satélite na fazenda nem sempre é desmate","Veja o que confunde a imagem",
  "O satélite aponta. O laudo explica.",
  "Alerta de satélite na fazenda nem sempre é desmate. Colheita, fogo, limpeza de pasto e seca forte também mudam a cor da imagem.\n\nQuando o alerta não corresponde ao que aconteceu, o laudo técnico mostra a diferença, com imagens de antes e depois e vistoria em campo.",
  [Lst("O que confunde a imagem",["Colheita e palhada no solo","Fogo que passou pela área","Limpeza de pasto já formado","Seca forte na vegetação"]),
   Pas("Como responder",["Localize o alerta no mapa da fazenda","Reúna imagens de antes e depois","Separe as autorizações e o CAR","Faça o laudo técnico com vistoria"])],
  "Inpe (Prodes); MapBiomas Alerta.", foto=44)

R("06-04","analise-pagina-por-pagina","kmz","Veja uma análise de fazenda pronta, página por página","Do contorno da área ao relatório.",
  "Quer ver uma análise de fazendas por dentro? Este é o relatório de uma fazenda fictícia. Primeiro, o mapa da área. Depois, a consulta ao Incra e ao CAR. Em seguida, embargos, desmatamento e as últimas safras. No fim, o resumo em cores: verde, amarelo e vermelho. Envie o KML e receba o da sua área.",
  None,"Tela do relatório de uma fazenda fictícia, passando as páginas.", conf="Sem dado de cliente; conferir o que o relatório traz na data.")

U("06-07","bahia-farm-show","inst","Começa hoje a Bahia Farm Show","Boa feira a quem faz o Oeste produzir.",
  "Semana de Bahia Farm Show em Luís Eduardo Magalhães.",
  "Começa hoje, em Luís Eduardo Magalhães, a Bahia Farm Show. É a semana em que o agro do Oeste mostra a sua força.\n\nA Ecoplan já passou de 4 mil projetos ao lado de quem produz. Boa feira e bons negócios.",
  None, foto=37, tel=1, conf="Datas da feira (07 a 12/06) e se a equipe vai estar lá.")

R("06-10","o-que-trava-o-financiamento","inst","Na feira: o que mais trava o financiamento da fazenda?","A resposta é de quem produz.",
  "Fomos à feira com uma pergunta: o que mais trava o financiamento da fazenda? Ouça três respostas de quem produz. Na maioria das vezes, o que falta é documento: CAR, licença, outorga ou matrícula. E isso se resolve antes de ir ao banco.",
  None,"Três respostas curtas de produtores, com legenda na tela.", q="E na sua fazenda, o que mais trava?", conf="Autorização por escrito de quem aparecer. Ajustar o texto às respostas gravadas.")

U("06-14","queima-controlada","fogo","Queima controlada: só com autorização e fora do período proibido","",
  "Fogo sem autorização vira problema.",
  "Queima controlada precisa de autorização do órgão ambiental e pode ser suspensa na seca. [CONFIRMAR: portaria do Inema para 2027.]\n\nAntes de acender, confira se o pedido foi aceito e se o período está liberado. Palhada incorporada e roçada são alternativas.",
  "Lei nº 14.944/2024; Inema.", itens=["Peça a autorização antes","Confira se o período está liberado","Avise os vizinhos","Mantenha equipe e água por perto"], conf="CONFIRMAR A DATA: portaria do Inema que suspende a queima em 2027.")

U("06-16","marco-na-divisa","geo","Achou um marco na divisa? Deixe onde está","Ele guarda a posição exata do limite da fazenda.",
  "Marco fora do lugar vira discussão de divisa.",
  "Achou um marco de concreto ou de metal na divisa? Deixe onde está. A plaquinha traz o código do ponto usado no georreferenciamento.\n\nSe o marco caiu ou foi arrancado, avise o responsável técnico para repor no lugar certo.",
  "Norma Técnica do Incra; Código Penal, art. 161.", foto=89)

R("06-18","tanque-de-diesel","lic","Tanque de diesel na fazenda: quando precisa de licença?","O tamanho do tanque faz diferença.",
  "Tem tanque de diesel na fazenda? Pela regra nacional, tanque aéreo de até 15 mil litros, só para uso próprio, fica dispensado da licença. Mas precisa seguir a norma técnica: bacia de contenção e piso que não deixa vazar. Acima disso, procure o órgão ambiental.",
  "Resolução Conama nº 273/2000, art. 1º.","Tanque real, bacia de contenção e piso.", conf="Regra do Inema e do município para tanque aéreo.")

R("06-22","gado-e-agua-do-rio","rl","O gado pode beber água no rio?","Pode, com cuidado para a margem.",
  "O gado pode beber água no rio? Pode. A lei permite o acesso de pessoas e animais à margem para buscar água. O que não pode é acabar com a mata do rio. A saída é simples: um corredor de acesso cercado ou um bebedouro fora da margem. O rebanho bebe e a mata fica de pé.",
  "Lei nº 12.651/2012, art. 9º.","Corredor de acesso, cerca e bebedouro.", foto=86)

U("06-25","vazio-sanitario-da-soja","campo","Soja: amanhã começa o vazio sanitário no Oeste","",
  "Sem soja no campo, a ferrugem perde força.",
  "Amanhã começa o vazio sanitário da soja no Oeste da Bahia. [CONFIRMAR: datas na portaria da Adab.] Nesse período, não pode haver planta viva de soja no campo.\n\nO objetivo é reduzir o fungo da ferrugem antes da próxima safra.",
  "Adab.", itens=["Elimine a soja que nasceu sozinha","Confira beiras de estrada e carreadores","Guarde o registro do serviço","Veja o período na portaria da Adab"], conf="CONFIRMAR A DATA: portaria da Adab para 2027/28 (em 2026: 26/06 a 07/10).")

C("06-28","origem-da-soja","car","Quem compra a sua soja vai pedir a origem","O pedido chega primeiro a quem planta",
  "De qual área veio esta soja?",
  "Quem compra a sua soja vai pedir a origem. A regra da União Europeia contra o desmatamento passa a valer em 30/06 também para micro e pequenas empresas de lá, e a cobrança chega a quem planta no Oeste da Bahia.\n\nSepare agora o mapa da área, o CAR e as autorizações.",
  [Lst("Separe antes da negociação",["Mapa da área plantada","Recibo do CAR","Autorizações de abertura de área","Contratos e notas da safra"]),
   Fra("Mesmo quem vende aqui dentro pode receber o pedido, porque o comprador exporta.","")],
  "Regulamento (UE) 2023/1115.", foto=65, conf="Data de 30/06/2027 para micro e pequenas empresas.")

R("07-01","credito-4-a-15-modulos","cred","Começa hoje: banco confere desmate em fazenda de 4 a 15 módulos","O que o banco passa a olhar.",
  "[CONFIRMAR A DATA] A partir de hoje, quem tem fazenda de 4 a 15 módulos fiscais também passa pela conferência de desmatamento no crédito rural. O banco verifica se houve retirada de vegetação nativa depois de 31 de julho de 2019. Se houve, é preciso mostrar a autorização ou a regularização. Confira o seu imóvel antes de ir ao banco.",
  "Resolução CMN nº 5.303/2026.","Pergunta na tela, mapa da fazenda e documentos.", foto=39, conf="CONFIRMAR A DATA: Resolução CMN 5.303 (houve pedido de adiamento).")

C("07-05","mesma-area-itr-diferente","itr","Duas fazendas iguais, ITR diferente. Por quê?","A resposta está no uso da terra",
  "Terra parada paga mais imposto.",
  "Duas fazendas do mesmo tamanho podem pagar ITR bem diferente. A alíquota depende da área total e do grau de utilização: quanto mais a terra é usada, menor o percentual.\n\nPor isso, declarar certo a lavoura e o pasto faz diferença na conta.",
  [Com("Duas fazendas de 900 hectares",[("Alíquota de 0,15%","Para quem usa 85% da área aproveitável"),("Alíquota de 3,30%","Para quem usa 40% da área aproveitável")]),
   Lst("O que conta como área usada",["Lavoura plantada no ano anterior","Pasto com a lotação mínima de gado","Extração vegetal autorizada","Granja e criação de peixes"])],
  "Lei nº 9.393/1996, arts. 10 e 11 e anexo.", des="duasfazendas", conf="Tabela de alíquotas no anexo da Lei 9.393/1996.")

U("07-07","outorga-sem-uso","agua","Três anos sem usar a água? Cuidado com a outorga","A lei permite suspender a outorga de quem não usa.",
  "Outorga parada pode ser suspensa.",
  "Tem outorga e não usa a água? A lei permite suspender a outorga depois de três anos seguidos sem uso.\n\nSe o pivô está parado ou o projeto atrasou, organize os registros e fale com o órgão antes que o prazo complete.",
  "Lei nº 9.433/1997, art. 15, II.", foto=12)

R("07-09","do-drone-ao-mapa","drone","Do drone ao mapa: a imagem vira medida","Foto de cima também mede.",
  "Do drone ao mapa em três passos. Primeiro, o voo cobre a área inteira. Depois, o programa junta centenas de fotos em uma imagem só. No fim, dá para medir talhão, estrada e represa na tela. Para a divisa no cartório, vale o georreferenciamento. Para o dia a dia da fazenda, o mapa resolve.",
  "Lei nº 6.496/1977 (ART).","Voo, montagem da imagem e medição na tela.", foto=1)

U("07-13","700-laudos","laudo","Mais de 700 laudos técnicos, sempre com responsável","Vistoria em campo, método e ART.",
  "Laudo bom é o que se explica sozinho.",
  "Desde 2009, a Ecoplan já emitiu mais de 700 laudos técnicos para banco, Receita, cartório e Justiça.\n\nCada um tem vistoria ou fonte dos dados, método explicado e responsável técnico com ART.",
  "Lei nº 6.496/1977.", foto=23, num="+700", rot="laudos técnicos", tel=1, conf="Atualizar o número com o escritório.")

R("07-16","fazenda-embargada","imob","Fazenda embargada: dá para comprar?","O embargo acompanha a área.",
  "Fazenda embargada: dá para comprar? Dá, mas com cuidado. O embargo acompanha a área, e a obrigação de regularizar passa para quem compra. Antes de assinar, consulte as listas do Ibama e do Inema, peça o processo completo e deixe no contrato quem resolve e em que prazo.",
  "Lei nº 12.651/2012, art. 2º, § 2º.","Consulta de embargo na tela e contrato sobre a mesa.")

C("07-19","como-ler-a-matricula","cart","Como ler a matrícula da fazenda em 1 minuto","Duas letras contam quase tudo",
  "R é registro. Av é averbação.",
  "Como ler a matrícula da fazenda? Procure duas letras. R é registro: compra, doação, partilha, hipoteca. Av é averbação: mudança de dado, certificação do Incra, baixa de dívida.\n\nLeia na ordem: descrição da área, último dono, dívidas abertas e averbações. Salve para consultar depois.",
  [Des("matricula","Modelo de matrícula","Exemplo fictício, só para mostrar onde olhar."),
   Lst("O que cada letra mostra",["R: compra, doação e partilha","R: hipoteca e outras garantias","Av: certificação do Incra","Av: baixa de dívida e correções"]),
   Pas("Leia nesta ordem",["Descrição e área do imóvel","Último dono registrado","Dívidas e bloqueios em aberto","Averbações mais recentes"])],
  "Lei nº 6.015/1973, arts. 167 e 176.", des="matricula")

R("07-22","area-na-matricula","topo","Sua fazenda tem o tamanho que está na matrícula?","Medição antiga pode ter erro.",
  "Sua fazenda tem o tamanho que está na matrícula? Muita medida antiga foi feita com corda, bússola ou só por estimativa. Hoje, a medição em campo mostra a área real. Se houver diferença, a lei permite corrigir direto no cartório, com planta, memorial e a concordância dos vizinhos.",
  "Lei nº 6.015/1973, art. 213.","Medição em campo e a comparação das duas áreas na tela.", foto=63)

C("07-26","limpeza-ou-supressao","asv","Limpar o pasto ou suprimir vegetação: onde está a linha?","A diferença muda o que você precisa pedir",
  "Pasto sujo é uma coisa. Cerrado em pé é outra.",
  "Limpar pasto formado é uma coisa. Derrubar vegetação nativa é outra, e só pode com autorização.\n\nNa dúvida, não comece pela máquina. Área parada há muitos anos e com árvores formadas pode ser tratada como vegetação nativa.",
  [Com("Qual é o seu caso?",[("Limpeza","Tirar rebrota e plantas invasoras de pasto já formado"),("Supressão","Derrubar vegetação nativa em pé, só com autorização")]),
   Lst("Pare e confira se houver",["Árvores com tronco formado","Área parada há muitos anos","Mata ligada a rio ou nascente","Espécie protegida no pasto"])],
  "Lei nº 12.651/2012, art. 26; Decreto BA nº 15.180/2014.", foto=33, conf="Conceito de limpeza de área no Inema.")

U("07-28","dia-do-agricultor","inst","Dia do Agricultor: o Oeste começa na sua mão","Obrigado por plantar todos os dias.",
  "Hoje o dia é de quem planta.",
  "28 de julho, Dia do Agricultor. O Oeste da Bahia começa na mão de quem planta, acompanha a chuva e recomeça a cada safra.\n\nNosso respeito e nossa gratidão a cada agricultor e agricultora da região.",
  None, foto=21, hora="8:30", hom=1, q="O que você colheu de melhor este ano?")

R("07-30","nascente-que-seca","rl","Nascente que seca na estiagem também é protegida?","O Supremo já respondeu.",
  "Nascente que seca na estiagem também é protegida? Sim. O Supremo decidiu que a nascente que só corre parte do ano tem a mesma proteção da que corre o ano inteiro: 50 metros de raio. Se ela aparece na chuva, ela conta. Marque no CAR e mantenha a área em volta.",
  "Lei nº 12.651/2012, art. 4º, IV; STF, ADI 4.903.","Nascente na seca e a faixa de 50 metros marcada na tela.")

C("08-03","regularizar-sem-licenca","lic","Já opera sem licença? Existe caminho para regularizar","É a licença corretiva",
  "Regularizar antes é diferente de responder a uma multa.",
  "A atividade já funciona e nunca teve licença? Existe caminho. A licença corretiva é para quem já opera e quer regularizar.\n\nO processo começa com um diagnóstico do imóvel e termina com condicionantes e prazos para cumprir.",
  [Pas("O caminho",["Diagnóstico da atividade e do imóvel","Documentos e estudos","Pedido da licença corretiva","Condicionantes e prazos"]),
   Fra("Regularizar por conta própria é diferente de responder a uma multa.","")],
  "Lei nº 15.190/2025.", conf="Licença corretiva na Lei 15.190/2025, ações no STF e regra do Inema.")

R("08-06","fogo-na-fazenda","fogo","Fogo entrou na fazenda: registre tudo no mesmo dia","O registro ajuda a mostrar de onde o fogo veio.",
  "O fogo entrou na sua fazenda? Depois de chamar os bombeiros e proteger as pessoas, registre tudo no mesmo dia. Fotos e vídeos com data, mapa da área queimada, boletim de ocorrência e aviso ao órgão ambiental. Esse registro ajuda a mostrar de onde o fogo veio.",
  "Inema; Ibama.","Fotos com data no celular, mapa da área e boletim.", conf="Como comunicar ao Inema e ao Ibama.", foto=15)

U("08-09","documentos-do-itr","itr","ITR 2027: separe estes documentos antes de declarar","",
  "Declaração do ITR começa pelos papéis.",
  "A declaração do ITR de 2027 vem aí. [CONFIRMAR: prazo na norma da Receita.] Antes de abrir o programa, separe os documentos do imóvel e confira os números do ano passado.\n\nÁrea plantada, pasto, Reserva Legal e APP mudam o valor do imposto.",
  "Lei nº 9.393/1996.", itens=["CIB e recibo do ano passado","Recibo do CAR","Área plantada e área de pasto","Valor da terra e benfeitorias"], conf="CONFIRMAR A DATA: norma da Receita para 2027 (em 2026: 10/08 a 30/09).")

R("08-12","um-dia-com-a-equipe","geo","Um dia com a equipe de georreferenciamento","Da estrada de terra ao mapa.",
  "Um dia com a equipe de georreferenciamento. De manhã, a gente confere o mapa e acha o primeiro marco. No campo, o aparelho grava cada ponto da divisa com precisão de centímetros. No fim do dia, tudo vai para o escritório e vira planta, memorial e certificação no Incra.",
  "Lei nº 10.267/2001.","Saída, marco, aparelho em campo e mapa no escritório.", conf="Autorização de quem aparecer e do dono da área.", foto=16)

C("08-16","embargo-e-multa","multa","Embargo e multa são diferentes: veja o caminho de cada um","Um para a atividade, o outro cobra um valor",
  "Pagar a multa não libera a área embargada.",
  "Embargo e multa costumam chegar juntos, mas são coisas diferentes. A multa é um valor, com prazo de defesa. O embargo para a atividade na área apontada até a regularização.\n\nPagar a multa não libera a área. Para isso, é preciso pedir o desembargo com os documentos em ordem.",
  [Com("Dois caminhos",[("Multa","Cobra um valor. Tem prazo de defesa e julgamento"),("Embargo","Para a atividade na área, até a regularização")]),
   Pas("Para levantar o embargo",["Não use a área embargada","Reúna o que regulariza a atividade","Faça o pedido no processo","Acompanhe a decisão do órgão"])],
  "Decreto nº 6.514/2008, arts. 3º, 15-B e 113.", foto=14)

U("08-18","baixa-no-cadastro-do-ibama","ibama","Parou a atividade? Dê baixa no cadastro do Ibama","Sem a baixa, a taxa trimestral pode continuar sendo cobrada.",
  "Taxa do Ibama chega a cada três meses.",
  "Parou uma atividade que está no cadastro do Ibama? Dê baixa. A taxa de controle, a TCFA, é cobrada a cada trimestre e pode continuar enquanto o cadastro estiver ativo.\n\nGuarde o comprovante do encerramento junto com os papéis da fazenda.",
  "Lei nº 6.938/1981, arts. 17-B a 17-G.")

R("08-20","chuva-relevo-e-solo","kmz","Chuva, relevo e solo da fazenda em um só documento","O que o mapa da fazenda conta.",
  "Quanto chove nesta fazenda? O terreno é plano? Qual é o tipo de solo? A análise de fazendas junta chuva, relevo e solo em um só documento, com a fonte de cada dado. É um bom começo para quem vai comprar, arrendar ou planejar a lavoura. Envie o KML da área e receba a sua.",
  None,"Telas do relatório: mapa de chuva, altitude e solo.", conf="O que a análise entrega na data.", foto=91)

U("08-24","area-preservada-e-itr","itr","Área preservada fora do ITR: o CAR ajuda a provar","Desde 2024, a lei aceita o CAR para mostrar a área que não paga imposto.",
  "Reserva Legal e APP não entram na conta do ITR.",
  "Reserva Legal e APP ficam fora da área tributável do ITR. Desde 2024, a lei permite usar o CAR para mostrar essas áreas, e o ato declaratório do Ibama deixou de ser obrigatório.\n\nDesde 2009, a Ecoplan já fez mais de 350 projetos de ITR e VTN.",
  "Lei nº 14.932/2024; Lei nº 9.393/1996, art. 10.", foto=43, tel=1, conf="Norma da Receita do ano (se ainda pede o ADA). Atualizar o número com o escritório.")

R("08-27","pe-no-chao-e-papel-na-mesa","imob","Comprar fazenda: pé no chão e papel na mesa","Hoje é o Dia do Corretor de Imóveis.",
  "Comprar fazenda é pé no chão e papel na mesa. Pé no chão para ver a terra, a água e a divisa. Papel na mesa para conferir matrícula, CAR, embargo e licença. Eu sou Juliano Marcon da Luz, engenheiro agrônomo e corretor de imóveis. Hoje é o nosso dia, e a melhor homenagem é um negócio seguro.",
  None,"Juliano na câmera, com o CRECI na tela.", q="O que você olha primeiro em uma fazenda?")

C("08-30","terra-no-nome-do-avo","cart","A terra ainda está no nome do avô?","Veja os passos para acertar",
  "Herança sem registro trava a venda e o crédito.",
  "A terra ainda está no nome do avô? É mais comum do que parece. Sem o registro da partilha, fica difícil vender, financiar ou dividir a fazenda.\n\nA parte jurídica é com o advogado da família. A medição, a divisão e os cadastros são com a gente.",
  [Pas("Cinco passos",["Inventário no cartório ou na Justiça","Partilha entre os herdeiros","Medição e divisão da área","Registro na matrícula","CCIR, CAR e Receita atualizados"]),
   Fra("Quanto mais gerações passam, mais assinaturas são necessárias.","")],
  "Código Civil, art. 1.784; Lei nº 6.015/1973.", foto=5)
