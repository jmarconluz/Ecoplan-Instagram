# -*- coding: utf-8 -*-
# Conteúdo das artes: março a maio de 2027.  R = Reel, C = carrossel, U = imagem única
from base import *

C("03-03","cadastro-no-sicar","car","Seu cadastro foi para o SICAR. Chegou tudo certo?","Quatro itens para conferir no CAR da fazenda",
  "O CAR da Bahia mudou de sistema. Confira o seu.",
  "O CAR dos imóveis rurais da Bahia passou para o SICAR, o sistema federal. O CEFIR completo migrou sozinho; o incompleto precisa ser refeito.\n\nAbra o cadastro e confira quatro itens: área total, Reserva Legal, APP e documentos do dono.",
  [Lst("Confira quatro itens",["Área total igual à da matrícula","Reserva Legal no lugar certo","Rios, nascentes e veredas marcados","Dono e documentos atualizados"]),
   Pas("Se algo não bater",["Guarde o comprovante do cadastro antigo","Entre no SICAR com a conta Gov.br do dono","Corrija o dado e salve o novo recibo"]),
   Fra("O CEFIR completo migrou sozinho. O incompleto precisa ser refeito no SICAR.","Inema, dezembro de 2026")],
  "Inema e SICAR.", conf="Situação da migração no Inema e no SICAR.")

R("03-05","medicao-no-celular","topo","Mediu a fazenda no celular? Veja para que serve","A medida do celular serve para se orientar, não para o cartório.",
  "Mediu a fazenda no celular? Ajuda a ter uma ideia, mas o erro pode passar de alguns metros em cada ponto. Para o cartório e para o Incra, a medida precisa de aparelho profissional e de responsável técnico. Use o celular para se orientar. Para a divisa, chame a topografia.",
  "Norma Técnica para Georreferenciamento de Imóveis Rurais (Incra).","Celular e aparelho GNSS lado a lado no mesmo ponto; mostrar as duas coordenadas na tela.",
  conf="Precisão exigida na norma do Incra em vigor.", foto=17)

C("03-09","sobreposicao-no-sigef","geo","Sobreposição no SIGEF: dois imóveis no mesmo chão","Entenda por que a certificação trava",
  "Duas medições não podem ocupar o mesmo chão.",
  "Sobreposição no SIGEF é quando duas medições cobrem o mesmo pedaço de terra. Enquanto isso não se resolve, a certificação do georreferenciamento não sai.\n\nO caminho é comparar os levantamentos, conferir a divisa em campo e corrigir a peça que está errada.",
  [Des("sobreposicao","O que é","As duas medições cobrem o mesmo chão. O sistema não certifica a segunda."),
   Lst("Por que acontece",["Medição antiga e pouco precisa","Divisa combinada só de boca","Descrição errada na matrícula","Vizinho certificado com limite errado"]),
   Pas("Como resolver",["Comparar os dois levantamentos","Conferir a divisa em campo, com o vizinho","Corrigir a peça técnica errada","Pedir a análise no Incra"])],
  "Lei nº 10.267/2001; Manual do SIGEF (Incra).", des="sobreposicao")

R("03-12","escritura-e-registro","cart","Escritura assinada não basta: falta registrar","Quem é o dono? Quem está no registro.",
  "Comprou a fazenda e assinou a escritura? Ainda falta um passo. Pela lei, a terra só passa para o seu nome com o registro na matrícula, no cartório de imóveis. Até lá, o vendedor continua como dono no papel. Assinou, registre.",
  "Código Civil, art. 1.245.","Escritura sobre a mesa; depois, a matrícula fictícia com o nome do novo dono.", foto=58)

C("03-15","um-laudo-para-cada-uso","laudo","Banco, Receita e Justiça: cada um pede um laudo diferente","Saiba qual pedir antes de contratar",
  "Para que o laudo vai servir? Comece por aí.",
  "O mesmo imóvel pode pedir laudos técnicos diferentes. O do banco avalia a garantia. O da Receita trata do valor da terra nua. O da Justiça responde a uma dúvida do processo.\n\nAntes de contratar, diga para que o laudo vai servir.",
  [Com("Cada laudo tem um uso",[("Banco","Avalia o imóvel dado em garantia"),("Receita","Comprova o valor da terra nua no ITR"),("Justiça","Responde às dúvidas do processo")]),
   Lst("Todo laudo precisa ter",["Objetivo claro","Vistoria e fonte dos dados","Método explicado","Responsável técnico e ART"])],
  "ABNT NBR 14.653-3; Lei nº 6.496/1977.", foto=57)

R("03-18","antes-de-arrendar","imob","Vai arrendar terra? Confira isto antes do aperto de mão","Arrendar também pede conferência.",
  "Vai arrendar terra para a próxima safra? Antes do aperto de mão, confira cinco papéis: a matrícula, o CCIR, a Reserva Legal no CAR, a licença e a outorga, se houver irrigação. Sem o CCIR, a lei nem permite arrendar. Conferir agora evita discussão depois.",
  "Lei nº 4.947/1966, art. 22.","Fala na beira da lavoura, com os cinco papéis aparecendo um a um na tela.")

U("03-22","350-outorgas","agua","Mais de 350 outorgas de água desde 2009","Água usada com documento e medida.",
  "Outorga é a autorização para usar a água do rio ou do poço.",
  "Hoje é o Dia Mundial da Água. Desde 2009, a Ecoplan já cuidou de mais de 350 outorgas de água. A outorga autoriza o uso da água do rio ou do poço e diz quanto pode ser captado.",
  None, foto=2, num="+350", rot="outorgas de água", tel=1, q="De onde vem a água da sua fazenda: rio ou poço?", conf="Atualizar o número com o escritório.")

U("03-25","rapp-ultima-semana","ibama","RAPP: o envio ao Ibama termina em 31 de março","",
  "Falta menos de uma semana para o RAPP.",
  "O relatório anual do Ibama, o RAPP, pode ser enviado até 31 de março. Ele vale para quem tem cadastro e exerce atividade da lista do Ibama.\n\nSepare os dados do ano passado, envie pelo site e guarde o comprovante.",
  "Lei nº 6.938/1981, art. 17-C; Ibama.", itens=["Confira se a sua atividade está na lista","Separe os dados do ano passado","Envie pelo site do Ibama","Guarde o comprovante"], conf="Prazo do RAPP entregue em 2027 (Ibama).")

C("03-30","represa-e-app","rl","Represa e piscinão precisam de faixa de mata em volta?","Depende de como a água foi parar ali",
  "Nem todo reservatório tem a mesma regra.",
  "Represa e piscinão precisam de faixa de mata em volta? Depende. Se a represa barrou um rio, a faixa é definida na licença. Se o reservatório foi escavado sem barrar curso d'água, a lei não exige faixa.\n\nCom menos de 1 hectare de lâmina, a faixa é dispensada, mas continua proibido retirar vegetação nativa sem autorização.",
  [Des("represa","Três casos, três regras","A faixa depende da origem da água e do tamanho da lâmina."),
   Lst("Antes da obra",["Outorga da água","Licença ambiental","Topografia da área que vai alagar","Projeto com responsável técnico"])],
  "Lei nº 12.651/2012, art. 4º, III e §§ 1º e 4º.", des="represa", foto=48)

R("04-02","como-salvar-o-kml","kmz","Como salvar o KML da fazenda no Google Earth","O arquivo KML guarda o contorno da fazenda.",
  "Para fazer a análise de fazendas, basta o arquivo KML com o contorno da área. No Google Earth do computador, desenhe ou abra o polígono, clique com o botão direito, escolha salvar lugar como e selecione KML. Depois, é só enviar no nosso site.",
  None,"Gravação de tela do Google Earth, passo a passo, até o envio no site.", conf="Testar o caminho no Google Earth antes de gravar.")

C("04-05","quatro-numeros-da-fazenda","ccir","Os 4 números da sua fazenda: sabe onde está cada um?","Matrícula, Incra, Receita e CAR",
  "A fazenda tem quatro números. Anote todos.",
  "Toda fazenda tem quatro números: a matrícula, no cartório; o código do imóvel, no Incra; o CIB, na Receita Federal; e o recibo do CAR, no SICAR.\n\nOs quatro precisam falar do mesmo imóvel, com a mesma área e o mesmo dono. Salve este post para conferir os seus.",
  [Lst("Onde está cada número",["Matrícula: cartório de imóveis","Código do imóvel: CCIR, do Incra","CIB: Receita Federal, para o ITR","Recibo do CAR: SICAR"]),
   Fra("Área, dono e município precisam ser iguais nos quatro. Se um não bate, comece por ele.","")],
  "Incra, Receita Federal e SICAR.", conf="Nome atual de cada número nos três órgãos.", foto=54)

R("04-08","notificacao-tem-prazo","multa","Notificação não é multa, mas tem prazo","Recebeu uma notificação? Olhe a data.",
  "Chegou uma notificação do órgão ambiental? Ela não é multa. É um pedido de documento ou de providência, e tem prazo. Primeiro, anote a data do recebimento. Depois, separe o que foi pedido e responda por escrito, com protocolo. Notificação sem resposta pode virar auto de infração.",
  "Decreto nº 6.514/2008.","Papel na mesa, caneta circulando a data, pasta com os documentos.", conf="O prazo é o que está escrito na notificação.")

U("04-12","800-matriculas","cart","Mais de 800 processos de matrícula e cartório","Do levantamento em campo ao registro de imóveis.",
  "Matrícula certa abre caminho para venda, partilha e crédito.",
  "Desde 2009, a Ecoplan já cuidou de mais de 800 processos de matrícula e cartório: averbação, retificação de área, divisão e unificação de imóveis.\n\nMatrícula em ordem facilita a venda, a partilha e o crédito.",
  "Lei nº 6.015/1973.", foto=56, num="+800", rot="processos de matrícula e cartório", tel=1, conf="Atualizar o número com o escritório.")

C("04-14","curva-de-nivel","topo","Curva de nível: a linha que segura a água e o solo","Amanhã é o Dia da Conservação do Solo",
  "Linha marcada a olho pode juntar água no lugar errado.",
  "Amanhã, 15 de abril, é o Dia Nacional da Conservação do Solo. A curva de nível liga pontos da mesma altura e ajuda a segurar a água da chuva na lavoura. Para funcionar, ela pede topografia: linha marcada a olho pode juntar água no lugar errado.",
  [Des("curvas","Como funciona","A linha segue a mesma altura do terreno. A água para, infiltra e não arrasta o solo."),
   Pas("Como se faz",["Levantar o relevo da área","Calcular a distância entre as linhas","Marcar as linhas em campo","Conferir depois das chuvas"])],
  None, foto=45, q="Sua fazenda tem curva de nível?")

R("04-16","regra-do-drone","drone","Tem drone na fazenda? A regra do voo mudou","Drone na fazenda também tem regra.",
  "Tem drone na fazenda? A regra do voo mudou em 2026. Três cuidados antes de decolar: confira se o aparelho está cadastrado na ANAC, veja se a área permite o voo e fique longe de pessoas e de pista de pouso. Voo certo protege a equipe e o equipamento.",
  "ANAC, RBAC nº 100; DECEA.","Drone decolando na beira da lavoura e a imagem de cima.", foto=4, conf="Texto do RBAC 100 e regra do DECEA em vigor.")

C("04-20","condicionantes-da-licenca","lic","Licença na mão? Agora começam as condicionantes","São as obrigações escritas na própria licença",
  "Licença tem data de vencimento e tarefa a cumprir.",
  "A licença ambiental saiu? Leia até o fim. É nela que ficam as condicionantes: relatórios, monitoramento e outras obrigações, cada uma com o seu prazo.\n\nMonte um calendário e guarde o protocolo de cada entrega. Isso faz diferença na renovação.",
  [Lst("O que costuma aparecer",["Relatórios com data de entrega","Monitoramento de água ou de solo","Sinalização e manutenção","Pedido de renovação no prazo"]),
   Pas("Monte o seu calendário",["Leia a licença inteira","Anote cada prazo","Guarde o protocolo de cada entrega","Programe um aviso 30 dias antes"])],
  "Lei Complementar nº 140/2011.", des="calendario")

R("04-23","assinatura-do-vizinho","geo","Precisa da assinatura do vizinho para georreferenciar?","A lei dispensa a assinatura, não o respeito à divisa.",
  "Precisa da assinatura do vizinho para georreferenciar? Desde 2019, a lei dispensa. Basta o dono declarar que respeitou os limites. Mas atenção: a divisa tem de estar certa em campo. Conversar com o vizinho antes da medição evita briga e retrabalho.",
  "Lei nº 6.015/1973, art. 176, § 13.","Pergunta na tela e resposta falada ao lado da cerca.", foto=84)

C("04-26","valor-da-terra-no-itr","itr","De onde sai o valor da terra usado no ITR?","O caminho do número, da prefeitura à Receita",
  "O valor da terra do município muda todo ano.",
  "De onde sai o valor da terra usado no ITR? As prefeituras informam à Receita os preços do município. A Receita usa essa tabela para comparar com o valor que o dono declarou.\n\nSe a sua área vale menos que a média, o laudo técnico mostra o motivo.",
  [Pas("O caminho do número",["A prefeitura informa o preço da terra","A Receita monta a tabela do município","O dono declara o valor do seu imóvel","O laudo comprova, se houver dúvida"]),
   Lst("O que muda o valor da terra",["Aptidão do solo","Localização e acesso","Tamanho do imóvel"])],
  "Lei nº 9.393/1996, art. 14; IN RFB nº 1.877/2019.", foto=18, conf="Prazo de 2027 para as prefeituras.")

R("04-29","aceiro-antes-da-seca","fogo","Aceiro: planeje antes da seca","A hora do aceiro é antes do fogo.",
  "A chuva está acabando no Oeste da Bahia. É a hora de planejar o aceiro, não quando o fogo aparecer. Escolha o traçado no mapa, proteja a Reserva Legal e as divisas e confira com o órgão ambiental se o serviço precisa ser comunicado. Aceiro bom é o que fica pronto antes da seca.",
  "Lei nº 14.944/2024; Inema.","Aceiro pronto em campo, com a largura medida na trena.", conf="Regra do Inema para abrir e limpar aceiro.")

C("05-03","modulos-fiscais","cred","Quantos módulos fiscais tem a sua fazenda?","Esse número define regras do crédito",
  "Área da fazenda dividida pelo módulo do município.",
  "Quantos módulos fiscais tem a sua fazenda? A conta é simples: divida a área do imóvel pelo módulo fiscal do município. O número aparece no CCIR.\n\nEle define se a propriedade é pequena, média ou grande e quando começa a conferência de desmatamento no crédito rural.",
  [Num("650 ÷ 65 = 10","Área do imóvel dividida pelo módulo fiscal do município","Exemplo: fazenda de 650 hectares, com módulo fiscal de 65, tem 10 módulos."),
   Lst("O que o número define",["Até 4: pequena propriedade","Acima de 4 até 15: média","Acima de 15: grande"]),
   Lst("A conferência no crédito rural",["Acima de 15 módulos: desde 04/01/2027","De 4 a 15 módulos: 01/07/2027","Até 4 módulos: 03/01/2028"])],
  "Lei nº 8.629/1993, art. 4º; Resolução CMN nº 5.303/2026.", conf="Datas da Resolução CMN 5.303 (houve pedido de adiamento).")

U("05-05","usar-a-reserva-legal","rl","Reserva Legal não é área perdida: veja o que pode","Colher frutos e sementes e fazer manejo sustentável, com regra.",
  "A Reserva Legal pode ser usada, com regra.",
  "Reserva Legal não é área perdida. A lei permite colher frutos, folhas e sementes e fazer o manejo sustentável da vegetação, com aprovação do órgão ambiental quando houver fim comercial.\n\nO que não pode é derrubar para plantar.",
  "Lei nº 12.651/2012, arts. 17 e 20 a 24.", foto=81)

R("05-07","como-medir-uma-floresta","inv","Como se mede uma floresta? Parcela por parcela","Ninguém conta árvore por árvore.",
  "Como se mede uma floresta? Ninguém conta árvore por árvore. A equipe sorteia parcelas, mede a grossura e a altura das árvores e identifica cada espécie. Com essa amostra, o engenheiro calcula o volume de toda a área. É isso que vai no inventário florestal.",
  "Lei nº 6.496/1977 (ART).","Trena, fita no tronco, placa da parcela e caderno de campo.", foto=71, conf="Autorização de quem aparecer e do dono da área.")

U("05-11","uso-insignificante","agua","Usa pouca água? Veja se basta o cadastro","A lei dispensa a outorga do uso insignificante, mas o limite é definido pelo órgão.",
  "Pouca água também precisa ser informada.",
  "Usa pouca água na fazenda? A lei dispensa de outorga os usos considerados insignificantes. O limite é definido pelo órgão gestor, e o uso precisa ser informado.\n\nAntes de instalar a bomba, confira em qual caso você está.",
  "Lei nº 9.433/1997, art. 12, § 1º.", conf="Limite do uso que não depende de outorga (Inema).")

R("05-14","fracao-minima","cart","Dá para dividir a fazenda em qualquer tamanho?","A menor parte permitida está no CCIR.",
  "Dá para dividir a fazenda em qualquer tamanho? Não. A lei fixa a menor parte em que um imóvel rural pode ser dividido. É a fração mínima de parcelamento, e ela aparece no CCIR. Vai repartir a terra entre irmãos? Comece por esse número.",
  "Lei nº 5.868/1972, art. 8º.","CCIR fictício com o campo da fração mínima em destaque.", foto=38)

U("05-17","car-depois-da-venda","car","Vendeu parte da fazenda? O CAR também muda","",
  "Dividiu a terra? Atualize o cadastro.",
  "Vendeu ou dividiu parte da fazenda? O CAR precisa acompanhar. Cada área nova passa a ter o seu cadastro, e o da área que ficou deve ser corrigido.\n\nSem isso, o mapa mostra um imóvel que já não existe.",
  "Decreto nº 7.830/2012, art. 6º.", des="divisao")

R("05-20","pasta-para-vender","imob","Vai vender a fazenda? Monte esta pasta antes do anúncio","Papel em ordem ajuda a fechar negócio.",
  "Vai vender a fazenda? Monte a pasta antes do anúncio: matrícula atualizada, CCIR, os últimos cinco anos de ITR, CAR, licença e outorga. Com tudo na mão, o comprador confere mais rápido e a negociação não para por falta de papel.",
  "Lei nº 6.015/1973; Lei nº 4.947/1966, art. 22.","Pasta aberta na mesa, com os seis documentos entrando um a um.", foto=32)

C("05-24","ccir-2027","ccir","CCIR 2027: emita e pague a taxa no prazo","Sem ele, a fazenda não pode ser vendida nem arrendada",
  "O CCIR vale depois da taxa paga.",
  "O CCIR de 2027 [CONFIRMAR: data de abertura e prazo da taxa no edital do Incra]. O certificado é emitido pela internet e só vale depois da taxa paga.\n\nDesde 2009, a Ecoplan já cuidou de mais de 500 projetos de CCIR.",
  [Pas("Passo a passo",["Entre no SNCR, no site do Incra","Informe o código do imóvel e o CPF do dono","Emita o certificado e pague a taxa","Confira se ele aparece como quitado"]),
   Num("+500","projetos de CCIR desde 2009","Números da Ecoplan até novembro de 2026.")],
  "Lei nº 4.947/1966, art. 22; Incra.", tel=1, conf="CONFIRMAR A DATA: edital do Incra (em 2026, abriu em 19/05). Atualizar o número com o escritório.")

R("05-26","barreiras-136-anos","inst","Barreiras, 136 anos: a gente faz parte dessa história","Parabéns, Barreiras!",
  "Barreiras faz 136 anos. Foi daqui que a Ecoplan acompanhou o Oeste virar uma das grandes regiões agrícolas do país. São mais de 35 anos ao lado de quem planta, cria e constrói esta cidade. Parabéns, Barreiras.",
  None,"Imagens reais da cidade, do campo e da equipe.", hora="8:30", hom=1, q="Há quantos anos você está no Oeste?", conf="Idade da cidade e programação da Prefeitura.")

U("05-28","informe-o-plantio","silv","Plantou eucalipto? Informe o plantio em até 1 ano","A lei pede o aviso para comprovar a origem da madeira.",
  "Plantar é livre. Informar é obrigação.",
  "Plantou eucalipto? O plantio não precisa de autorização, mas deve ser informado ao órgão ambiental em até um ano. É esse aviso que comprova a origem da madeira na hora do corte e da venda.",
  "Lei nº 12.651/2012, art. 35, § 1º.", foto=25)
