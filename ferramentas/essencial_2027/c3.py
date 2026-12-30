# -*- coding: utf-8 -*-
# Conteúdo das artes: setembro a dezembro de 2027
from base import *

R("09-02","silo-e-armazem","lic","Vai construir silo ou armazém? Veja a licença antes","Obra parada custa mais que conferir.",
  "Vai construir silo ou armazém na fazenda? Antes da obra, descubra três coisas: o porte, o local e qual órgão licencia. Dependendo do tamanho, pode ser a prefeitura ou o Inema. Com a resposta na mão, o projeto já nasce certo.",
  "Lei Complementar nº 140/2011.","Obra ou silo real, com o porte escrito na tela.", conf="Porte e tipo de licença no município e no Inema.")

U("09-06","colheita-do-eucalipto","silv","Vai colher eucalipto? Veja o que informar ao órgão","O registro do plantio e do corte acompanha a madeira.",
  "Madeira com origem comprovada vende melhor.",
  "Vai colher eucalipto? Floresta plantada pode ser cortada, mas a origem da madeira precisa estar comprovada. É aí que entram o registro do plantio e a informação do corte ao órgão ambiental.\n\nConfira antes de contratar a máquina e o transporte.",
  "Lei nº 12.651/2012, art. 35.", foto=53, conf="Registro do plantio e do corte no Inema.")

U("09-08","estrada-e-erosao","topo","Estrada mal locada vira erosão na primeira chuva","O traçado certo segue o relevo.",
  "A água escolhe o caminho mais fácil: a estrada.",
  "Estrada mal locada vira erosão na primeira chuva. Quando o traçado desce reto, a água ganha força e leva o solo junto.\n\nCom o levantamento do relevo, a estrada acompanha o terreno e a água sai pelos lados. Setembro é a hora de corrigir, antes de a chuva voltar.",
  "Lei nº 6.496/1977 (ART).", foto=93)

R("09-10","cerrado-em-pe","rl","Cerrado em pé também trabalha pela lavoura","Amanhã é o Dia do Cerrado.",
  "Cerrado em pé também trabalha pela lavoura. Ele guarda água no solo, segura a enxurrada e abriga abelhas e outros bichos que ajudam a plantação. Amanhã é o Dia Nacional do Cerrado. No Oeste da Bahia, produzir e conservar cabem na mesma fazenda.",
  "Embrapa Cerrados.","Imagens reais do Cerrado perto da lavoura.", q="Que bicho do Cerrado já apareceu na sua fazenda?", conf="Dado da Embrapa sobre água e polinização.", foto=94)

C("09-14","contestar-alerta-no-credito","alerta","Crédito travado por alerta de satélite? Veja como contestar","Comece pedindo o motivo ao banco",
  "Alerta não é sentença.",
  "O crédito rural travou por causa de um alerta de satélite? Peça ao banco o motivo por escrito e confira o ponto no mapa da fazenda.\n\nSe havia autorização ou se não houve desmate, junte os documentos e o laudo técnico e peça nova análise.",
  [Pas("Quatro passos",["Peça ao banco o motivo por escrito","Confira o alerta no mapa do imóvel","Junte CAR, autorização e laudo","Peça nova análise"]),
   Lst("Documentos que ajudam",["Autorização de supressão","Imagens de antes e depois","Laudo técnico com ART","Termo de compromisso, se houver"])],
  "Manual de Crédito Rural; Resolução CMN nº 5.303/2026.", conf="Regra em vigor no Manual de Crédito Rural.")

R("09-17","cerca-que-recupera","prad","Recuperar a área pode começar com uma cerca","Às vezes, basta deixar a área descansar.",
  "Recuperar a área pode começar com uma cerca. Onde ainda há raiz e semente no solo, tirar o gado e o fogo já permite que a vegetação volte. É a regeneração natural, um dos métodos que a lei aceita. Onde o solo está exposto, é preciso plantar. O projeto mostra qual é o seu caso.",
  "Lei nº 12.651/2012, art. 61-A, § 13.","A mesma área cercada, antes e depois.", foto=85)

U("09-20","vazio-sanitario-do-algodao","campo","Algodão: começa hoje o vazio sanitário no Oeste","",
  "Sem algodão no campo, o bicudo perde abrigo.",
  "Começa hoje o vazio sanitário do algodão no Oeste da Bahia. [CONFIRMAR: datas na portaria da Adab.] Nesse período, não pode haver planta viva de algodão no campo.\n\nA medida reduz o bicudo antes do próximo plantio.",
  "Adab.", itens=["Destrua a soqueira","Elimine as plantas que nasceram sozinhas","Confira beiras de estrada e algodoeira","Veja o período na portaria da Adab"], conf="CONFIRMAR A DATA: portaria da Adab (em 2026: 20/09 a 20/11).")

R("09-23","quanta-agua-o-poco-tira","agua","Sabe quanta água o seu poço tira por dia?","A outorga diz quanto pode. O medidor mostra quanto foi.",
  "Sabe quanta água o seu poço tira por dia? O hidrômetro mostra o volume. O horímetro mostra quantas horas a bomba trabalhou. Com os dois, dá para comparar com o limite da outorga. Anote a leitura toda semana. Na renovação, esse caderno vale muito.",
  "Lei nº 9.433/1997; condicionantes da outorga.","Hidrômetro e horímetro reais e a anotação no caderno.", foto=3)

U("09-27","900-cadastros","car","Mais de 900 projetos de CAR e Cefir","Do primeiro cadastro à correção no SICAR.",
  "CAR certo é a base de tudo: crédito, licença e venda.",
  "Desde 2009, a Ecoplan já fez mais de 900 projetos de CAR e Cefir. O cadastro é a base para crédito rural, licença, supressão e venda do imóvel.\n\nSe o seu está parado ou com pendência, vale conferir antes de o prazo chegar.",
  "Lei nº 12.651/2012, art. 29.", foto=47, num="+900", rot="projetos de CAR e Cefir", tel=1, conf="Atualizar o número com o escritório.")

U("09-29","ultimo-dia-do-itr","itr","ITR: amanhã é o último dia para declarar","",
  "Declarou? Guarde o recibo.",
  "Amanhã é o último dia para entregar a declaração do ITR de 2027. [CONFIRMAR: prazo na norma da Receita.] Quem perde o prazo paga multa.\n\nAntes de enviar, confira a área, o valor da terra e as áreas de Reserva Legal e APP. Depois, guarde o recibo.",
  "Lei nº 9.393/1996.", num="Amanhã", rot="é o último dia para declarar o ITR", conf="CONFIRMAR A DATA: norma da Receita para 2027 (em 2026: até 30/09).")

R("10-01","papeis-para-a-fiscalizacao","multa","A fiscalização chegou: quais papéis deixar à mão?","Pasta pronta deixa a visita mais tranquila.",
  "A fiscalização chegou na fazenda. Quais papéis deixar à mão? CAR, licença ou dispensa, outorga da água, autorização das áreas abertas e o cadastro do Ibama, se a atividade pedir. Receba a equipe, acompanhe a visita e peça cópia de tudo o que for assinado.",
  "Inema; Ibama.","Pasta sendo aberta na mesa da sede.", foto=61, conf="A lista muda com a atividade.")

U("10-05","arvore-isolada","asv","Árvore sozinha no meio do talhão: pode tirar?","Só com autorização. E algumas espécies são protegidas.",
  "Uma árvore só também tem regra.",
  "Aquela árvore sozinha no meio do talhão atrapalha o pivô ou a máquina. Pode tirar? Só com autorização do órgão ambiental, e algumas espécies são protegidas por lei.\n\nAntes de cortar, identifique a árvore e peça a autorização.",
  "Lei nº 12.651/2012; Inema.", foto=13, conf="Corte de árvore isolada e espécies protegidas (Inema).")

R("10-08","plantio-da-soja","campo","Soja: plantio liberado no Oeste","A janela abriu.",
  "[CONFIRMAR A DATA] Plantio da soja liberado no Oeste da Bahia. A partir de hoje, quem está dentro da regra da Adab já pode semear. Confira a sua região, respeite o fim da janela e faça o cadastro da lavoura no prazo. Boa chuva e boa safra.",
  "Adab.","Plantadeira em campo.", q="Já começou a plantar?", conf="CONFIRMAR A DATA: portaria da Adab para 2027/28 (em 2026: 08/10 a 31/12).")

U("10-12","dia-do-engenheiro-agronomo","inst","Por trás de cada laudo, um engenheiro agrônomo","12 de outubro, Dia do Engenheiro Agrônomo.",
  "Quem assina também pisa na terra.",
  "12 de outubro, Dia do Engenheiro Agrônomo. Por trás de cada mapa, laudo e projeto há alguém que estudou o solo, a água e a planta e que responde pelo que assina.\n\nNossa homenagem a todos os colegas que trabalham no Oeste da Bahia.",
  None, foto=66, hora="8:30", hom=1, conf="Trocar a foto por uma do Juliano em campo.")

R("10-14","area-em-disputa","imob","A área tem disputa? Onde procurar antes de comprar","Quatro lugares para olhar.",
  "A área tem disputa? Antes de comprar, procure em quatro lugares. Na matrícula, veja bloqueios e ações anotadas. No SIGEF, veja se há sobreposição. Na Justiça, tire as certidões do vendedor e do imóvel. E, no campo, converse com os vizinhos. Quem mora ao lado costuma saber primeiro.",
  "Lei nº 6.015/1973, art. 167.","Quatro cenas curtas: matrícula, mapa, certidão e cerca.")

C("10-18","500-licenciamentos","lic","Mais de 500 licenciamentos: veja o caminho de um deles","Da primeira visita à licença na mão",
  "Licença é um processo com começo, meio e tarefa.",
  "Desde 2009, a Ecoplan já cuidou de mais de 500 licenciamentos ambientais. O caminho começa com uma visita e termina com a licença e as condicionantes.\n\nO que mais atrasa um pedido é documento vencido e exigência sem resposta.",
  [Pas("O caminho",["Visita e levantamento de dados","Estudo e mapas","Protocolo no órgão","Resposta às exigências","Licença e condicionantes"]),
   Lst("O que mais atrasa",["Documento do imóvel vencido","Área diferente no mapa e na matrícula","Exigência sem resposta no prazo"])],
  "Lei Complementar nº 140/2011.", foto=0, tel=1, conf="Atualizar o número com o escritório.")

C("10-20","prazo-do-georreferenciamento","geo","Georreferenciamento: faltam 2 anos para o prazo","A exigência vale para todos os tamanhos",
  "Dois anos passam rápido no campo.",
  "Faltam dois anos para o prazo do georreferenciamento dos imóveis rurais. [CONFIRMAR: Decreto nº 12.689/2025 e decisão judicial de 2026.]\n\nMedição, certificação e cartório levam tempo. E quem vai vender, dividir ou financiar não deve esperar o fim do prazo.",
  [Des("tempo","Linha do tempo","A lei é de 2001. O prazo único foi definido em 2025."),
   Lst("Por que não deixar para o fim",["Divisa com vizinho leva tempo","Certificação e cartório têm fila","Venda e crédito não esperam"])],
  "Decreto nº 4.449/2002; Decreto nº 12.689/2025.", des="tempo", conf="CONFIRMAR A DATA: vigência do Decreto 12.689/2025 (há decisão judicial sobre ele).")

R("10-22","borda-de-chapada","rl","Borda de chapada também tem faixa protegida","São 100 metros a partir da quebra do relevo.",
  "Borda de chapada também tem faixa protegida. Pela lei, são pelo menos 100 metros, medidos na horizontal, a partir da quebra do relevo. No Oeste da Bahia, com tanta serra e tanta chapada, isso muda o desenho do talhão. Antes de abrir ou plantar perto da borda, meça.",
  "Lei nº 12.651/2012, art. 4º, VIII.","Imagem aérea da borda, com a faixa marcada na tela.", foto=90)

U("10-26","madeira-com-documento","ibama","Lenha e madeira nativa só viajam com documento","É o Documento de Origem Florestal, o DOF.",
  "Sem o DOF, a carga pode ser apreendida.",
  "Lenha, estaca e tora de madeira nativa só podem ser transportadas com o Documento de Origem Florestal, o DOF. Ele mostra de onde a madeira saiu e para onde vai.\n\nPeça antes de carregar o caminhão. Sem documento, a carga pode ser apreendida.",
  "Lei nº 12.651/2012, art. 36.", itens=["Origem: autorização de supressão","Destino: quem vai receber","Volume e espécie da madeira","Documento junto com a carga"], conf="Regra atual do DOF e do Sinaflor (Ibama).")

R("10-29","outorga-na-venda","agua","Vendeu a fazenda? A outorga não muda de dono sozinha","Precisa pedir a transferência.",
  "Vendeu a fazenda? A outorga da água não muda de dono sozinha. O novo proprietário precisa pedir a transferência ao órgão que emitiu. Leve a matrícula atualizada, a outorga em vigor e os documentos do comprador. Até lá, quem responde pelo uso da água é quem está no papel.",
  "Lei nº 9.433/1997; Inema.","Três passos na tela, com a bomba ou o pivô ao fundo.", conf="Transferência de titularidade no Inema.", foto=59)

C("11-01","corrigir-o-itr","itr","Errou na declaração do ITR? Dá para corrigir","Quanto antes, melhor",
  "Erro no ITR se corrige com a retificadora.",
  "Errou na declaração do ITR? Dá para corrigir com a declaração retificadora. Ela substitui a anterior e precisa sair antes de a Receita abrir a fiscalização daquele ano.\n\nConfira principalmente a área usada, a Reserva Legal, a APP e o valor da terra.",
  [Lst("Erros comuns",["Área plantada menor que a real","Reserva Legal e APP de fora","Valor da terra sem base","Dono ou área desatualizados"]),
   Pas("Como corrigir",["Separe o recibo da declaração","Refaça com os dados certos","Envie a retificadora","Guarde os documentos por 5 anos"])],
  "Lei nº 9.393/1996; Receita Federal.", conf="Regra da declaração retificadora na norma do ano.")

R("11-04","mudas-na-chuva","prad","Choveu: hora de plantar as mudas","A chuva é a melhor irrigação.",
  "Choveu no Oeste da Bahia? É hora de plantar as mudas da recuperação. Com o solo úmido, a raiz pega mais rápido. Abra a cova, coloque a muda, firme a terra e proteja da formiga. Depois, anote quantas foram plantadas e fotografe. Isso entra no relatório para o órgão.",
  "Projeto de recuperação (PRAD).","Plantio real: cova, muda e proteção.", foto=24, q="Quanto choveu aí esta semana?")

C("11-08","tres-ultimas-safras","kmz","O que esta área plantou nas três últimas safras?","O satélite guarda a resposta",
  "A área que o anúncio mostra é a que produz?",
  "O que esta área plantou nas três últimas safras? A análise de fazendas mostra o uso do solo por satélite, safra a safra, a partir do contorno em KML.\n\nAjuda quem vai comprar, arrendar ou financiar a conferir se a área produz o que foi dito.",
  [Des("safras","Safra a safra","Exemplo fictício de uma mesma área em três anos."),
   Lst("Para quem serve",["Quem vai comprar a terra","Quem vai arrendar","Quem financia a safra"])],
  None, foto=40, conf="Fazenda fictícia; conferir o que o relatório traz na data.")

U("11-10","400-inventarios","inv","Mais de 400 inventários florestais feitos em campo","Árvore medida, espécie identificada, volume calculado.",
  "O inventário vem antes da autorização.",
  "Desde 2009, a Ecoplan já fez mais de 400 inventários florestais. É esse estudo que mostra as espécies e o volume de madeira antes do pedido de supressão.\n\nSem ele, o pedido não anda.",
  "Lei nº 6.496/1977 (ART).", foto=82, num="+400", rot="inventários florestais", tel=1, conf="Atualizar o número com o escritório.")

R("11-12","nota-de-exigencia","cart","O cartório devolveu o documento? Veja como responder","Nota de exigência se responde.",
  "O cartório devolveu o documento? Calma. A nota de exigência diz o que falta para registrar. Leia ponto a ponto, corrija a peça ou junte o documento pedido e apresente de novo dentro do prazo. Se você não concorda com a exigência, a lei permite levar a dúvida ao juiz.",
  "Lei nº 6.015/1973, art. 198.","Nota fictícia na tela, com cada item sendo marcado.")

R("11-16","embargo-e-credito","cred","Área embargada trava o crédito da fazenda inteira?","Depende da regra e do caso.",
  "Área embargada trava o crédito da fazenda inteira? Depende do embargo e da regra do crédito rural em vigor. Por isso, o primeiro passo é saber exatamente qual área está embargada e por quê. Com o mapa e o processo na mão, dá para conversar com o banco e pedir o desembargo.",
  "Manual de Crédito Rural.","Pergunta na tela e mapa com a área embargada em destaque.", conf="Regra de embargo em vigor no Manual de Crédito Rural.")

U("11-19","plantio-do-algodao","campo","Algodão: domingo abre o plantio no Oeste","",
  "Domingo começa a janela do algodão.",
  "Domingo abre o plantio do algodão no Oeste da Bahia. [CONFIRMAR: datas na portaria da Adab.] Antes de semear, confira o fim do vazio sanitário e o cadastro da área.\n\nBom plantio a todos.",
  "Adab.", num="Domingo", rot="abre o plantio do algodão no Oeste", conf="CONFIRMAR A DATA: portaria da Adab (em 2026: 21/11 a 10/02).")

C("11-22","eucalipto-na-lei","silv","Eucalipto: o que a lei mudou e o que ficou","Menos burocracia, mas ainda com regra",
  "Plantar eucalipto ficou mais simples, não sem regra.",
  "Desde 2024, a silvicultura não está mais na lista federal de atividades potencialmente poluidoras. O que ficou: informar o plantio, respeitar APP e Reserva Legal e ter autorização para abrir área nativa.\n\nAntes de plantar, confira o CAR e a regra do estado.",
  [Com("Mudou e ficou",[("Mudou","Silvicultura fora da lista federal de atividades poluidoras"),("Ficou","Informar o plantio, respeitar APP e Reserva Legal")]),
   Lst("Antes de plantar",["CAR em dia","Área já aberta","Distância de rios e nascentes","Plantio informado ao órgão"])],
  "Lei nº 14.876/2024; Lei nº 12.651/2012, art. 35.", foto=74, conf="Regra do Inema para silvicultura.")

R("11-25","seis-meses-depois","drone","A mesma área, seis meses depois","Maio e novembro, vistos do mesmo ponto.",
  "A mesma área, seis meses depois. Em maio, a seca chegando. Em novembro, a chuva de volta. O drone voa no mesmo ponto e na mesma altura, e a diferença aparece: onde a planta voltou, onde o solo ainda está exposto e por onde a água desceu. Comparar é o melhor jeito de decidir.",
  None,"Dois voos no mesmo ponto: um em maio, outro em novembro.", foto=10, conf="Gravar o primeiro voo em maio.")

C("11-29","como-se-avalia-a-terra","laudo","Como um laudo chega ao valor da terra","Não é palpite: é comparação",
  "Preço pedido não é valor de mercado.",
  "Como um laudo chega ao valor da terra? Não é palpite. O engenheiro vistoria o imóvel, pesquisa áreas parecidas na região e ajusta as diferenças de solo, água, acesso e tamanho.\n\nNo fim, o laudo mostra o valor e o método, para o banco, a Receita ou a Justiça conferirem.",
  [Pas("Quatro etapas",["Vistoria do imóvel","Pesquisa de áreas parecidas","Ajuste das diferenças","Valor e margem do cálculo"]),
   Lst("O que pesa no valor",["Aptidão do solo","Água e energia","Acesso","Documento em dia"])],
  "ABNT NBR 14.653-3.")

U("12-01","500-multas-e-embargos","multa","Mais de 500 casos de multas e embargos","A primeira atitude é a mesma em todos: olhar o prazo.",
  "Prazo perdido é defesa perdida.",
  "Desde 2009, a Ecoplan já atuou em mais de 500 casos de multas e embargos ambientais. Cada um tem a sua história, mas o começo é igual: anotar a data, ler o auto e responder no prazo.\n\nRecebeu um documento da fiscalização? Não deixe na gaveta.",
  "Decreto nº 6.514/2008.", foto=55, num="+500", rot="casos de multas e embargos", tel=1, conf="Atualizar o número; sem promessa de resultado.")

R("12-03","pendencia-no-car","car","Chegou pendência no CAR? Veja onde responder","O aviso fica dentro do sistema.",
  "Chegou pendência no CAR? O aviso aparece dentro do SICAR, na área do proprietário. Entre com a conta Gov.br, abra o cadastro e veja o que o órgão pediu. Pode ser um documento, um ajuste no mapa ou uma explicação. Responda por ali mesmo e guarde o comprovante.",
  "SICAR.","Gravação de tela com cadastro fictício.", conf="Tela atual do SICAR; sem dado de cliente.", foto=46)

C("12-07","vencimentos-de-2028","lic","Anote os vencimentos de 2028: licença, outorga e cadastros","Um calendário para salvar",
  "Dezembro é bom para olhar as datas do ano que vem.",
  "Antes do recesso, anote os vencimentos de 2028. Licença, outorga, autorização de supressão, CCIR, ITR e Ibama têm datas diferentes.\n\nA renovação da licença deve ser pedida 120 dias antes do vencimento. Salve este post e confira os seus papéis.",
  [Lst("Anote a data de",["Licença ambiental","Outorga de água","Autorização de supressão","CCIR e ITR","Relatório e taxa do Ibama"]),
   Num("120 dias","antes do vencimento: é o prazo para pedir a renovação da licença","Lei Complementar nº 140/2011, art. 14, § 4º")],
  "Lei Complementar nº 140/2011.", des="calendario2")

R("12-10","area-de-alagamento","topo","Represa nova: quanto de área vai alagar?","A topografia responde antes da obra.",
  "Represa nova: quanto de área vai alagar? A topografia responde antes da obra. Com as curvas de nível, dá para ver até onde a água chega, qual é o volume e se ela pega estrada, vizinho ou mata. Esse desenho entra no pedido de outorga e de licença. Primeiro o mapa, depois a máquina.",
  "Lei nº 9.433/1997; Lei nº 6.496/1977.","Curvas de nível na tela e a água subindo.")

R("12-13","tres-perguntas-ao-dono","imob","Três perguntas para o dono antes de visitar a fazenda","As respostas economizam a viagem.",
  "Vai visitar uma fazenda à venda? Faça três perguntas antes de pegar a estrada. A área do anúncio é a mesma da matrícula? A água tem outorga? A área aberta tem autorização? Se a resposta for vou ver, espere o documento chegar. A visita fica muito melhor.",
  None,"Fala no carro ou na porteira, com as três perguntas na tela.", foto=92)

U("12-16","recesso-2027","inst","Recesso de fim de ano","[CONFIRMAR: período do recesso]",
  "Voltamos em janeiro.",
  "Comunicado: recesso de fim de ano.\n\n[CONFIRMAR: último dia de atendimento e data de retorno.]\n\nObrigado pela confiança e pela parceria em 2027.",
  None, tel=1, hom=1, conf="CONFIRMAR A DATA: período do recesso, a definir pelo Juliano.")

C("12-20","credito-ate-4-modulos","cred","Em 03/01, a regra do crédito chega ao imóvel pequeno","Vale para fazendas de até 4 módulos fiscais",
  "Use o recesso para conferir o seu imóvel.",
  "Em 3 de janeiro de 2028, a conferência de desmatamento no crédito rural chega às fazendas de até 4 módulos fiscais. [CONFIRMAR: Resolução CMN nº 5.303/2026.]\n\nUse os dias de recesso para conferir o CAR e os alertas da sua área.",
  [Num("até 4","módulos fiscais: é a faixa que entra na conferência","Resolução CMN nº 5.303/2026"),
   Lst("Confira no recesso",["CAR em dia","Alertas de desmatamento no imóvel","Autorização das áreas abertas","Laudo técnico, se houver dúvida"])],
  "Resolução CMN nº 5.303/2026.", conf="CONFIRMAR A DATA: Resolução CMN 5.303 (03/01/2028).")

U("12-24","boas-festas-2027","inst","Boas festas a quem faz o Oeste produzir","Saúde, união e chuva na hora certa.",
  "Boas festas!",
  "Boas festas a quem faz o Oeste da Bahia produzir. Que não falte saúde, união e chuva na hora certa para cada família do campo.\n\nObrigado por mais um ano de confiança.\n\nEquipe Ecoplan",
  None, foto=64, hora="8:30", hom=1)

C("12-28","2027-em-numeros","inst","2027 em números: obrigado pela confiança","O ano da Ecoplan ao lado de quem produz",
  "Obrigado por este ano.",
  "2027 em números. [PREENCHER: trabalhos do ano por serviço, fechados pelo escritório.]\n\nCada número é uma fazenda que ficou em dia. Obrigado pela confiança.",
  [], None, hom=1, q="Qual é o plano para a fazenda em 2028?", conf="PREENCHER: números de 2027 fechados pelo escritório. Slides internos ficam para dezembro.")

U("12-30","prazos-de-janeiro-de-2028","inst","Janeiro de 2028: os primeiros prazos do ano","",
  "Três datas para começar 2028 em dia.",
  "Janeiro de 2028 já começa com prazo. Anote três datas e entre no ano com os papéis em ordem.\n\nFeliz ano novo e boa safra.",
  "ANA; Banco Central; Ibama.", itens=["1º a 31/01: declaração de uso da água (ANA)","03/01: crédito rural, imóvel de até 4 módulos","1º/02: abre o relatório anual do Ibama"], conf="Conferir os três prazos no fim de dezembro de 2027.")
