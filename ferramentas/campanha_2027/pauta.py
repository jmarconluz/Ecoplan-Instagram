# -*- coding: utf-8 -*-
# Pauta visual de 2027 no padrão "nível de campanha": para cada post, a palavra ou o número da cena, a foto e o encaixe.
# Os textos (título, apoio, slides, Story, fonte) de março a dezembro vêm de ../essencial_2027 (c1, c2 e c3); os de janeiro e fevereiro estão aqui.
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"essencial_2027"))
import c1,c2,c3
from base import P,FECHO,Lst,Pas,Com,Fra,Num
U="u:"
def Tab(t,i,nota=""): return dict(t="T",titulo=t,itens=i,nota=nota)
def Ima(t,x,svg="",foto=None): return dict(t="I",titulo=t,texto=x,svg=svg,foto=foto)
# k = letras da cena · f = foto (Pexels, ou u: Unsplash) · m = encaixe · alt = o que a foto mostra
V={
"03-03":dict(k="CAR",f="4766351",m="ceu",lim=.09,ky=.415,ky_story=.395,ky_google=.375,alt="gado no pasto ao pôr do sol"),
"03-05":dict(k="CELULAR",f="26821806",m="ceu",alt="caminho de terra entre plantas douradas, com horizonte limpo"),
"03-09":dict(k="SIGEF",f="12340776",m="chao",alt="vista aérea de talhões separados por cercas vivas"),
"03-12":dict(k="REGISTRO",f="4766342",m="ceu",oc=(.05,.16),oc_google=(.0,.05),alt="estrada de terra que leva à sede de uma fazenda, no fim da tarde"),
"03-15":dict(k="LAUDO",f="9742091",m="ceu",alt="vista aérea de uma árvore no meio da lavoura de soja, ao amanhecer"),
"03-18":dict(k="ARRENDAR",f="38422711",m="ceu",cor="verde",q=dict(fx=.40),larg_google=.80,ky_google=.345,oc=(.08,.20),alt="lavoura de soja em linhas, com terra vermelha entre as plantas"),
"03-22":dict(k="+350",t="outorgas de água desde 2009",f="17685268",m="chao",alt="vista de cima de um pivô com lavoura verde e sede de terra vermelha no centro"),
"03-25":dict(k="RAPP",f="9719121",m="ceu",q=dict(fx=.44),oc=(.08,.20),alt="silo metálico ao lado de uma linha de trem, em região agrícola"),
"03-30":dict(k="REPRESA",f="105231",m="ceu",alt="represa ao lado de uma estrada de terra, com árvores e pasto"),
"04-02":dict(k="KML",f="34031021",m="chao",alt="vista de cima de uma lavoura verde com caminho em curva"),
"04-05":dict(k="4",f="4783409",m="ceu",tam_story=.56,ky_story=.235,alt="árvore sozinha no pasto, com o sol se pondo atrás"),
"04-08":dict(k="PRAZO",f="9388190",m="ceu",alt="pôr do sol sobre uma lavoura em linhas"),
"04-12":dict(k="+800",t="processos de matrícula e cartório",f="20854824",m="ceu",alt="nível de topografia amarelo sobre tripé, no meio do campo verde"),
"04-14":dict(k=["CURVA","DE NÍVEL"],t="A linha que segura a água e o solo",f="19299965",m="ceu",alt="lavoura plantada em faixas curvas, acompanhando o relevo, sob céu carregado"),
"04-16":dict(k="DRONE",f="442587",m="ceu",solto=True,q=dict(yh=.86,alvo=.80,fx=.42),q_story=dict(pad=.55,alvo=.58),q_capa=dict(pad=.55,alvo=.57),q_google=dict(alvo=1.005),ky=.235,ky_story=.235,ky_capa=.24,ky_google=.14,alt="silhueta de um drone em voo diante do sol, no fim da tarde"),
"04-20":dict(k="LICENÇA",f="17765488",m="ceu",alt="caminho entre fileiras de lavoura verde, com morros ao fundo"),
"04-23":dict(k="VIZINHO",f=U+"1773505152933-abce5bf2b6a0",m="ceu",oc=(.06,.18),alt="cerca escura entre dois pastos, sob céu azul com nuvens"),
"04-26":dict(k="R$/ha",f="31226931",m="chao",luz=dict(sat=1.15,quente=.2),alt="duas colheitadeiras vistas de cima, em faixas de lavoura colhida"),
"04-29":dict(k="ACEIRO",f="33622183",m="ceu",cor="branco",oc=(.04,.12),fundo=.55,alt="vista aérea de fumaça sobre o campo, com o sol baixo"),
"05-03":dict(k="MÓDULO",f="12340763",m="ceu",alt="vista aérea de talhões verdes até o horizonte"),
"05-05":dict(k=["RESERVA","LEGAL"],f=U+"1784727529182-03fc8d3f709d",m="ceu",luz=dict(cont=1.22,sat=1.2,quente=.2),alt="mata fechada sobre morros, vista do alto"),
"05-07":dict(k="FLORESTA",f=U+"1509414556967-312906f278a0",m="dentro",larg=.90,larg_feed=.84,dx_feed=-.05,cobre=.02,fundo=.34,alt="troncos altos de uma floresta, lado a lado"),
"05-11":dict(k="ÁGUA",f="17765487",m="ceu",alt="aspersor de irrigação lançando água sobre a lavoura"),
"05-14":dict(k="DIVIDIR",f="1595108",m="chao",alt="vista de cima de uma colheitadeira na linha entre duas lavouras"),
"05-17":dict(k="VENDEU?",f="31226933",m="ceu",alt="duas colheitadeiras ao longe, na colheita da soja"),
"05-20":dict(k="À VENDA",f="1297307",m="ceu",alt="pasto dourado com gado e mata ao fundo, no fim da tarde"),
"05-24":dict(k="CCIR",f="4766352",m="ceu",alt="estrada de terra na beira do pasto, com o sol baixo"),
"05-26":dict(k="136",f="12635776",m="ceu",alt="sol nascendo sobre o campo, com nuvens coloridas"),
"05-28":dict(k="1 ANO",f="5029774",m="dentro",alt="mãos segurando uma muda sobre a terra escura"),
"06-01":dict(k="ALERTA",f="21856659",m="chao",luz=dict(exp=-.35,sat=1.15),alt="vista aérea de uma clareira no meio da mata"),
"06-04":dict(k="ANÁLISE",f="34031020",m="ceu",oc=(.02,.07),q_story=dict(alvo=.34),q_capa=dict(alvo=.35),q_google=dict(alvo=.36,estica=4),ky_google=.105,larg_google=.72,dx_google=-.09,alt="vista aérea de uma lavoura verde contornada por uma estrada"),
"06-07":dict(k=["BOA","FEIRA"],f="19327950",m="ceu",tam=.86,oc=(.09,.24),q=dict(alvo=.60),q_google=dict(alvo=.70,estica=2.6),tam_google=.72,ky=.235,ky_story=.27,ky_google=.235,alt="colheitadeira descarregando grãos em um caminhão"),
"06-10":dict(k="TRAVA?",f="31226932",m="ceu",alt="colheitadeira ao lado de uma carreta, na lavoura de soja madura"),
"06-14":dict(k="QUEIMA",f="33622180",m="chao",obj=None,q=dict(fy=.62),alt="linha de fogo avançando sobre a palhada, vista do alto"),
"06-16":dict(k="MARCO",f=U+"1595337882901-bf6a7aaa4566",m="dentro",cobre=.02,ky=.40,ky_story=.42,ky_capa=.44,ky_google=.36,alt="cerca de arame com mourões de madeira na beira do campo"),
"06-18":dict(k="DIESEL",f="40650621",m="ceu",q=dict(pad=.36,alvo=.575,fx=.62,estica=2.2),q_story=dict(pad=.62,alvo=.53,fx=.63),q_capa=dict(pad=.62,alvo=.515,fx=.63),q_google=dict(pad=0,alvo=.845,fx=.60,estica=2.2),ky=.215,ky_story=.225,ky_capa=.225,ky_google=.14,alt="trator parado na beira da lavoura"),
"06-22":dict(k="GADO",f=U+"1561043394-9f7d16d9ae37",m="ceu",alt="gado deitado em um pasto verde, sob céu azul"),
"06-25":dict(k="SOJA",f="30509173",m="ceu",tam_google=.62,q_google=dict(alvo=.40,estica=1.9),oc_google=(.02,.08),alt="campo colhido e seco, com uma árvore ao longe"),
"06-28":dict(k="ORIGEM",f=U+"1560493676-04071c5f467b",m="ceu",oc=(.05,.14),cor="verde",alt="linhas de soja nova ao nascer do sol"),
"07-01":dict(k="4 A 15",f="38555859",m="ceu",q=dict(alvo=.45),alt="colheitadeira em campo dourado, com morros ao fundo"),
"07-05":dict(k="ITR",f="12340774",m="chao",alt="vista aérea de duas áreas vizinhas, uma plantada e outra em pousio"),
"07-07":dict(k="3 ANOS",f="30509170",m="ceu",alt="campos secos e dourados, com árvores ao longe"),
"07-09":dict(k="MAPA",f="17685263",m="ceu",alt="vista aérea de uma sede de fazenda, com terra vermelha e pivôs"),
"07-13":dict(k="+700",t="laudos técnicos, sempre com responsável",f="11190466",m="dentro",larg=.92,cobre=.02,alt="mãos de agricultor segurando terra escura"),
"07-16":dict(k="EMBARGO",f="34152067",m="dentro",larg=.88,dx=.035,cobre=.010,fundo=.38,alt="porteira de madeira fechada, com árvores em volta"),
"07-19":dict(k="MATRÍCULA",f="4766360",m="ceu",ky_google=.21,dx_google=.02,larg_google=.92,alt="estrada de terra que leva à sede de uma fazenda, sob céu azul"),
"07-22":dict(k="TAMANHO",f="96715",m="dentro",larg=.94,cobre=.035,fundo=.36,luz=dict(exp=-.35),alt="lavoura de milho novo iluminada pelo sol"),
"07-26":dict(k="PASTO",f="4919741",m="ceu",alt="vacas no pasto, com a mata logo atrás"),
"07-28":dict(k="AGRICULTOR",f="15678267",m="dentro",cor="verde",corte=.55,ky=.34,ky_story=.36,ky_capa=.36,ky_google=.22,fundo=.95,alt="mãos segurando terra com uma muda, contra o céu claro"),
"07-30":dict(k="NASCENTE",f="34748279",m="chao",obj=None,q=dict(fx=.42),fundo=.30,al=.98,alt="queda d'água entre paredões de pedra, com um poço de água clara"),
"08-03":dict(k="CAMINHO",f="4766344",m="ceu",q=dict(yh=.60,alvo=.62,fx=.86),q_story=dict(alvo=.56,fx=.84),q_google=dict(alvo=None,yh=None,fx=1.0,fy=.27,z=1.42),ky=.20,ky_story=.235,ky_google=.20,larg_google=.86,dx_google=.04,mz=1.4,mx=1.0,fecho=dict(fx=.66,z=1.1),alt="estrada de terra na sombra das árvores, com o sol baixo"),
"08-06":dict(k="FOGO",f="12027859",m="ceu",q=dict(yh=.74,alvo=.68),q_story=dict(alvo=.60),q_capa=dict(alvo=.60),ky=.36,ky_story=.37,ky_capa=.37,ky_google=.30,luz=dict(exp=.25),alt="incêndio na vegetação, com fumaça escura e uma árvore à frente"),
"08-09":dict(k=["ITR","2027"],k_google="ITR 2027",f="30509172",m="ceu",oc=(.05,.14),alt="estrada em curva no meio de campos dourados"),
"08-12":dict(k="1 DIA",f="1094544",m="ceu",alt="porteira aberta e estrada de terra ao pôr do sol"),
"08-16":dict(k=["MULTA OU","EMBARGO?"],f="11620160",m="ceu",oc=(.08,.20),alt="pôr do sol sobre campos verdes, com nuvens coloridas"),
"08-18":dict(k="PAROU?",f="9719120",m="ceu",q=dict(alvo=None,fx=1.0,fy=.62,z=1.16),q_story=dict(fx=.61,fy=1.0,z=1.22),q_google=dict(fy=.72,z=1.12),larg=.80,larg_story=.90,larg_google=.58,dx=.075,dx_story=.0,dx_google=.205,ky=.25,ky_story=.26,ky_google=.35,alt="silo na neblina, com o sol nascendo atrás"),
"08-20":dict(k="RELEVO",f="34748280",m="ceu",alt="paredões de chapada com vale coberto de mata"),
"08-24":dict(k="MATA",f="17892636",m="chao",alt="vista de cima de talhões cercados por mata fechada"),
"08-27":dict(k="COMPRAR",f="4783423",m="ceu",cor="verde",q=dict(fx=.42),oc=(.07,.20),alt="pasto aberto com árvores ao longe, no fim da tarde"),
"08-30":dict(k="HERANÇA",f="19335767",m="ceu",mais_perto=.80,q=dict(yh=.76,alvo=.62),q_story=dict(alvo=.54),q_google=dict(alvo=.66),ky=.575,ky_story=.49,ky_google=.56,larg_google=.86,luz=dict(exp=.4,quente=.3),alt="árvore antiga sozinha no campo, ao entardecer"),
"09-02":dict(k="SILO",f="9742092",m="ceu",alt="conjunto de silos metálicos no meio da lavoura"),
"09-06":dict(k="CORTE",f="3385",m="ceu",oc=(.08,.22),luz=dict(pe=.93,sat=.98),alt="pilha alta de toras de madeira, sob céu azul com nuvens"),
"09-08":dict(k="ESTRADA",f="19694972",m="ceu",q=dict(fx=.80),oc=(.08,.22),alt="estrada de terra com marcas da água, ao lado da lavoura"),
"09-10":dict(k="CERRADO",f="4731106",m="ceu",luz=dict(exp=.45,sat=1.25,quente=.25),alt="paisagem de Cerrado com campos e árvores até o horizonte"),
"09-14":dict(k="CRÉDITO",f="31226934",m="ceu",fundo=.44,alt="colheitadeiras levantando poeira na lavoura de soja madura"),
"09-17":dict(k="CERCA",f=U+"1760636549266-bfa580315552",m="ceu",q=dict(alvo=.36),q_story=dict(alvo=.40),q_capa=dict(alvo=.42),q_google=dict(alvo=.47),alt="cerca de madeira no pasto, com mata ao fundo"),
"09-20":dict(k="ALGODÃO",f="13924878",m="ceu",q_google=dict(alvo=.68),larg_google=.70,dx_google=.17,ky_google=.13,alt="fardos redondos de algodão no campo já colhido"),
"09-23":dict(k="POÇO",f="40650630",m="ceu",q=dict(fx=.462),ky_google=.205,tam_google=.62,oc=(.12,.40),alt="aspersores de pivô molhando a lavoura"),
"09-27":dict(k="+900",f="8754407",m="chao",alt="vista aérea de lavouras cercadas por mata"),
"09-29":dict(k="AMANHÃ",f="9388187",m="ceu",alt="fim de tarde no pasto, com gado em silhueta"),
"10-01":dict(k="PAPÉIS",f="4766358",m="ceu",oc=(.06,.18),alt="sede de fazenda ao longe, sob céu azul com nuvens"),
"10-05":dict(k="SOZINHA",f="10082010",m="ceu",alt="árvore sozinha no meio da lavoura madura"),
"10-08":dict(k="PLANTIO",f="2889440",m="ceu",alt="trator trabalhando a terra antes do plantio"),
"10-12":dict(k="AGRÔNOMO",f=U+"1625246333195-78d9c38ad449",m="dentro",cobre=.018,fundo=.36,ky=.42,ky_story=.42,ky_capa=.44,ky_google=.36,alt="entrelinha de milho vista de dentro da lavoura"),
"10-14":dict(k="DISPUTA",f="105239",m="dentro",larg=.86,larg_google=.80,dx_google=.045,cobre=.012,fundo=.32,alt="porteira fechada no fim de um caminho entre árvores"),
"10-18":dict(k="+500",f="34031022",m="chao",alt="vista aérea de uma lavoura verde cortada por um caminho"),
"10-20":dict(k="2 ANOS",f="4783417",m="ceu",alt="árvore sozinha no pasto, com o sol se pondo"),
"10-22":dict(k="100 m",f="37755146",m="ceu",luz=dict(exp=.55,sat=1.2,quente=.2),alt="borda de chapada com paredões e vegetação embaixo"),
"10-26":dict(k="DOF",f="11765701",m="ceu",q_google=dict(alvo=.70),tam_google=.76,tam_story=.80,ky_story=.205,alt="carroceria carregada de toras de madeira na estrada"),
"10-29":dict(k="OUTORGA",f="12635778",m="chao",obj=None,alt="rio visto de cima, em curvas no meio da vegetação"),
"11-01":dict(k="ERROU?",f="105249",m="ceu",q_story=dict(pad=.60),q_capa=dict(pad=.60),alt="gado em silhueta no alto de um morro, sob nuvens"),
"11-04":dict(k="CHOVEU",f="34300364",m="chao",obj=None,fundo=.36,q=dict(pad=.20,espelho=True,fy=1.0,z=1.33),q_story=dict(pad=.50,z=1.25),q_capa=dict(pad=.50,z=1.25),q_google=dict(pad=0,fy=.92,z=1.0),ky=.52,ky_story=.42,ky_capa=.415,ky_google=.60,alt="mãos plantando uma muda na terra úmida"),
"11-08":dict(k="3 SAFRAS",f="1595104",m="chao",alt="colheitadeira vista de cima, entre faixas de lavoura"),
"11-10":dict(k="+400",t="inventários florestais feitos em campo",f=U+"1786326036144-d28397a94a00",m="ceu",tam=.8,ky=.17,ky_story=.24,ky_google=.18,alt="árvore alta vista de baixo, dentro da mata"),
"11-12":dict(k="CARTÓRIO",f="4766372",m="ceu",alt="pasto com árvores e céu claro, no fim da tarde"),
"11-16":dict(k="INTEIRA?",f="12340777",m="ceu",alt="vista aérea de campos verdes sob nuvens"),
"11-19":dict(k="DOMINGO",f="13924872",m="ceu",q=dict(fx=1.0,z=1.16),q_story=dict(z=1.0),q_google=dict(z=1.78),alt="campo branco de algodão pronto para a colheita"),
"11-22":dict(k="EUCALIPTO",f=U+"1639051119236-475ab61f5bc3",m="dentro",cobre=.018,fundo=.34,alt="plantio de eucalipto visto de baixo"),
"11-25":dict(k="6 MESES",f="6226991",m="ceu",alt="árvore grande no meio de lavouras, sob céu carregado"),
"11-29":dict(k="VALOR",f="17685266",m="ceu",oc=(.05,.14),luz=dict(exp=.15),alt="morros verdes iluminados pelo sol da tarde"),
"12-01":dict(k="+500",f="4783436",m="ceu",alt="gado no pasto sob nuvens escuras, no fim da tarde"),
"12-03":dict(k="PENDÊNCIA",f="12340771",m="chao",ky=.56,ky_story=.45,ky_capa=.46,ky_google=.40,alt="vista aérea de lavouras com faixa de mata"),
"12-07":dict(k="2028",f="12635777",m="ceu",alt="sol nascendo sobre a lavoura, com nuvens em faixas"),
"12-10":dict(k="QUANTO?",f="26903710",m="ceu",alt="represa tranquila refletindo as nuvens"),
"12-13":dict(k="3",f="3045199",m="ceu",tam=.92,tam_story=.70,tam_capa=.70,tam_google=.9,dx_story=.17,dx_capa=.17,dx_google=-.21,ky_story=.265,ky_capa=.275,ky_google=.32,alt="estrada de terra e árvores contra o sol da tarde"),
"12-16":dict(k="RECESSO",a="Voltamos em janeiro.",f="4766403",m="ceu",q=dict(fx=.52),q_story=dict(pad=.34,alvo=.50,estica=2.4),ky_story=.20,oc=(.06,.20),brilho=.15,alt="estrada de terra no fim da tarde, com um cachorro parado na beira"),
"12-20":dict(k="03/01",larg_google=.62,dx_google=.19,ky_google=.186,f="9388188",m="ceu",larg_story=.80,dx_story=.05,alt="árvore no alto de um morro verde, sob nuvens"),
"12-24":dict(k="Boas festas",f="33786600",m="ceu",script=1,festa=1,t="a quem faz o Oeste produzir",fundo=.40,brilho=.15,ky=.34,ky_story=.34,ky_google=.26,alt="sol nascendo sobre a lavoura verde em linhas"),
"12-28":dict(k="OBRIGADO",f="9719123",m="ceu",alt="morros cobertos de lavoura ao amanhecer"),
"12-30":dict(k="JANEIRO",f="12635774",m="ceu",lista=1,alt="campo preparado ao lado das árvores, no fim da tarde"),
}
# desenhos antigos trocados por slides do padrão novo (mesmo conteúdo)
D27={
"sobreposicao":Ima("O que é","As duas medições cobrem o mesmo chão. O sistema não certifica a segunda.",svg='<path d="M120 330L520 250L590 560L190 640Z" fill="#fff" fill-opacity=".16" stroke="#fff" stroke-width="6"/><path d="M430 400L900 330L950 700L470 770Z" fill="#CFEFC6" fill-opacity=".20" stroke="#9BE08A" stroke-width="6"/><path d="M430 400L551 382L590 560L450 594Z" fill="#FF8A3C" fill-opacity=".72" stroke="#FFB27A" stroke-width="5"/><g font-family="Mont" font-weight="700" fill="#fff" style="text-shadow:0 2px 12px rgba(0,0,0,.6)"><text x="200" y="440" font-size="40">Fazenda A</text><text x="650" y="600" font-size="40">Fazenda B</text></g>'),
"represa":Com("Três casos, três regras",[("Barrou rio","A faixa de mata é definida na licença"),("Escavado, sem barrar rio","A lei não exige faixa"),("Até 1 hectare de água","Faixa dispensada")]),
"curvas":Ima("Como funciona","A linha segue a mesma altura do terreno. A água para, infiltra e não arrasta o solo."),
"matricula":Tab("Modelo de matrícula",[("R-1","Compra e venda: novo dono"),("R-2","Hipoteca a favor do banco"),("Av-3","Certificação do Incra"),("Av-4","Baixa da hipoteca")],"Exemplo fictício, só para mostrar onde olhar."),
"tempo":Tab("Linha do tempo",[("2001","A lei cria a exigência"),("2027","Faltam 2 anos"),("2029","Prazo: 21 de outubro")],"O prazo único foi definido em 2025."),
"safras":Tab("Safra a safra",[("1","Soja"),("2","Milho"),("3","Algodão")],"Exemplo fictício de uma mesma área em três anos."),
}
FIM={"03-03":"A gente confere o CAR com você.","03-09":"A gente compara as medições e mostra a saída.","03-15":"Diga o uso. A gente prepara o laudo.","03-30":"A gente mostra a faixa certa no mapa.","04-05":"A gente confere os quatro números com você.","04-14":"A gente marca a linha antes da máquina entrar.","04-20":"A gente acompanha as condicionantes com você.","04-26":"A gente comprova o valor da sua terra.","05-03":"A gente calcula e confere antes do banco.","05-24":"A gente emite e confere o seu CCIR.","06-01":"A gente prepara o laudo do seu imóvel.","06-28":"A gente organiza a origem da sua safra.","07-05":"A gente revisa o ITR da sua fazenda.","07-19":"A gente lê a matrícula com você.","07-26":"Na dúvida, pergunte antes de ligar a máquina.","08-03":"A gente cuida da licença do começo ao fim.","08-16":"Recebeu um documento? A gente lê com você.","08-30":"A gente acerta a terra da família no papel.","09-14":"A gente monta a resposta para o banco.","10-18":"Vamos cuidar da próxima licença?","10-20":"A gente mede e certifica a sua divisa.","11-01":"A gente revisa a declaração antes da Receita.","11-08":"Envie o KML e receba a análise.","11-22":"A gente orienta do plantio ao corte.","11-29":"A gente mostra o valor e o método.","12-07":"A gente confere as suas datas de 2028.","12-20":"A gente confere o seu imóvel no começo do ano."}
SOVIDEO=("06-04","06-10","11-25")
POSTS=[]
for p in P:
    d=p["data"][5:]; v=dict(V[d]); q=dict(p); it=q.pop("itens",None); q.pop("foto",None); q.pop("q",None)
    q.update(t=v.pop("t",None) or (p["rot"] if p.get("num") else p["titulo"]),a=v.pop("a",None) if "a" in v else (p.get("apoio") or (p["st"] if p["tipo"]=="U" and not p.get("hom") else "")))
    if v.pop("lista",None): q["lista"]=it; q["a"]=""
    q.update(v); q["slides"]=[D27[s["des"]] if s["t"]=="D" else s for s in p["slides"]]; q["fim"]=FIM.get(d) or FECHO.get(p["serv"],""); q["pb"]=d not in SOVIDEO; POSTS.append(q)
def novo(tipo,data,dir,serv,k,t,a,f,m,alt,st="",slides=(),fonte=None,fim="",**x): POSTS.append(dict(tipo=tipo,data=f"2027-{data}",dir=dir,serv=serv,k=k,t=t,a=a,f=f,m=m,alt=alt,st=st,slides=list(slides),fonte=fonte,fim=fim,**x))
# ---------- janeiro e fevereiro (mesmos fatos e fontes das artes que estavam agendadas; nomes com -v27 para trocar no Metricool sem cache)
def fx(p,t): p["fonte"]=t; return p
v27={n:n+"-v27" for n in ["arte","story","google","capa"]+[f"slide-{i}" for i in range(1,10)]}
J="2027/01/2027-01-"; F="2027/02/2027-02-"
novo("C","01-04",J+"04_itr-laudo-vtn","itr","ITR","A Receita questionou o valor da terra da sua fazenda?","O laudo sustenta o valor declarado","13912529","ceu","lavoura madura até o horizonte, sob céu azul com nuvens finas",
 "A Receita questionou o valor da terra no ITR? O laudo sustenta o valor declarado.",
 [fx(Lst("O que a Receita compara",["O valor da terra que você declarou","Os preços de terras do sistema dela","As áreas informadas na declaração"]),"Lei nº 9.393/1996, arts. 8º, 10 e 14."),
  Lst("O laudo sustenta o valor",["Segue a norma ABNT NBR 14.653-3","Só a terra nua entra no valor","Leva responsável técnico e ART"]),
  Num("1º/01","é a data que vale: o ITR de 2027 usa o preço da terra em 1º de janeiro.","Fonte: Lei nº 9.393/1996, arts. 1º e 8º.")],fim="A gente prepara o laudo do valor da terra.",nomes=v27)
novo("C","01-06",J+"07_lei-antidesmatamento-ue","car","EUROPA","Lei antidesmatamento da União Europeia já está em aplicação","Vale desde 30/12/2026 para empresas médias e grandes","31226915","ceu","colheitadeiras trabalhando em uma lavoura extensa, vistas do alto",
 "Quem vende soja e carne para a Europa agora precisa mostrar a origem.",
 [fx(Com("Três condições para vender à Europa",[("Sem desmatamento recente","Área não desmatada depois de 31/12/2020"),("Dentro da lei do país","Produção conforme a legislação de origem"),("Com localização","A empresa declara onde o produto foi produzido")]),"Regulamento (UE) 2023/1115, arts. 3º e 9º.")],fim="O comprador pediu os dados da sua área? A gente organiza.",oc=(.015,.05),nomes=v27)
novo("U","01-08",J+"13_ana-declaracao-uso-da-agua","agua","31","de janeiro: último dia para declarar a água usada em 2026","Para quem capta em rio federal, como o São Francisco.","local:../nivel_campanha/arte/ana_fundo.jpg","ceu","pivô central ao pôr do sol","de janeiro: último dia para declarar à ANA a água usada em 2026.",nomes=v27,so=("story","google"))
novo("C","01-11",J+"10_ccir","ccir","CCIR","Vender, arrendar ou dividir a fazenda? O CCIR vem antes","É a identidade do imóvel no Incra","4783406","ceu","pasto aberto no fim da tarde, com horizonte limpo",
 "Vai vender, arrendar ou dividir a fazenda? O CCIR vem antes.",
 [Lst("O que é o CCIR",["Comprova o cadastro da fazenda no Incra","É emitido a cada exercício","Só vale com a taxa quitada"]),
  fx(Lst("Sem CCIR, o negócio não sai",["Venda e promessa de venda","Arrendamento e hipoteca","Desmembramento e partilha"]),"Lei nº 4.947/1966, art. 22, §§ 1º e 2º."),
  Lst("O que conferir no seu",["Exercício: em janeiro, vale o de 2026","Taxa quitada","Dados que vão para a escritura"])],fim="A gente atualiza o cadastro e emite o CCIR.",nomes=v27)
novo("U","01-14",J+"25_ibama-rapp","ibama","1º","de fevereiro: abre o relatório anual do Ibama","O RAPP informa as atividades de 2026. O prazo vai até 31 de março.","local:../nivel_campanha/arte/silo_fundo.jpg","ceu","silos no fim da tarde, com folhas de soja na frente","de fevereiro: abre o RAPP, o relatório anual do Ibama.",ky_google=.36,dx_google=.27,tam_google=.95,nomes=v27,so=("story","google"))
novo("C","01-19",J+"16_defesa-auto-de-infracao","multa","DEFESA","Recebeu um auto de infração? O prazo já está contando","O que fazer no mesmo dia","4783407","ceu","estrada de terra com árvores e cerca, sob céu azul-esverdeado",
 "Recebeu um auto de infração? O prazo da defesa já está contando.",
 [Pas("No mesmo dia",["Anote a data do recebimento","Guarde tudo o que foi entregue","Leia a infração, a área e o valor"]),
  Num("20 dias","é o prazo da defesa no processo do Ibama. No Inema e nos municípios, confira na notificação.","Fonte: Lei nº 9.605/1998, art. 71, I."),
  Lst("Uma boa defesa se apoia em provas",["Licenças, outorgas, CAR e autorizações","Imagens de satélite de várias datas","Laudo técnico com ART"])],fim="A gente prepara a defesa dentro do prazo.",nomes=v27)
novo("U","01-20",J+"19_algodao-semeadura","campo","10","de fevereiro: fim da semeadura do algodão no Oeste","Calendário da Adab para a safra 2026/27, no controle do bicudo.","local:../nivel_campanha/arte/alg_fundo.jpg","dentro","capulho de algodão contra o céu azul","de fevereiro: fim da semeadura do algodão no Oeste.",nomes=v27,so=("story","google"))
novo("C","01-22",J+"28_demarcacao-de-divisas","topo","DIVISA","A cerca nova está mesmo no lugar certo?","Três coisas tiram a cerca da divisa","105221","ceu","árvore ao lado da cerca, com o pasto verde até o horizonte",
 "A cerca nova está mesmo na divisa?",
 [Lst("Por que a cerca sai do lugar",["Marco antigo ou perdido","Linha traçada a olho","Descrição antiga na matrícula"]),
  Pas("Como a topografia acha a linha",["Mede cada vértice com GNSS","Confere com a matrícula","Implanta os marcos no terreno"]),
  Lst("O que fica no fim do serviço",["Planta e memorial descritivo","Marcos para construir a cerca","Arquivos digitais para o GPS"])],fim="A gente marca a divisa antes da cerca.",q=dict(fx=.36),q_google=dict(fx=.24,z=1.3),oc=(.05,.16),luz=dict(exp=.35),nomes=v27)
novo("S","01-26",J+"26_educacao-ambiental","inst","CONHECER","","","18777921","dentro","sol entre as árvores da mata","Quem conhece a água, o solo e a vegetação da fazenda cuida melhor de cada um deles.",cobre=.02,larg=.92,ch="26 de janeiro, Dia Mundial da Educação Ambiental",nomes=v27)
def Org(n,s,i,f): return dict(t="O",nome=n,sub=s,itens=i,fonte=f)
novo("C","01-26",J+"26_guia-dos-orgaos","inst",["QUAL","ÓRGÃO?"],"Quem resolve o quê na sua fazenda","Guia rápido para salvar","19923057","ceu","caminho de terra no meio do campo dourado, sob céu azul com nuvens",
 "Incra, Receita, cartório, Inema, Ibama, ANA ou prefeitura: quem resolve o quê?",
 [Org("Incra","Cadastro e divisas do imóvel",["CCIR","Cadastro no SNCR","Certificação no SIGEF"],"Lei nº 4.947/1966, art. 22; Lei nº 10.267/2001."),
  Org("Receita","Imposto e cadastro fiscal",["ITR, declarado todo ano","Cafir, o cadastro na Receita","Quitação dos 5 últimos exercícios"],"Lei nº 9.393/1996, arts. 20 e 21; IN RFB nº 2.203/2024."),
  Org("Cartório","A propriedade no papel",["Matrícula","Desmembramento e unificação","Retificação de área"],"Lei nº 6.015/1973, arts. 176, 213 e 234."),
  Org("Inema","Meio ambiente e água na Bahia",["Licença ambiental","Outorga de rios estaduais e poços","CAR e supressão de vegetação"],"Lei estadual nº 10.431/2006; Lei estadual nº 11.612/2009."),
  Org("Ibama","Cadastros e fiscalização federal",["CTF, o cadastro da atividade","RAPP, o relatório anual","Autos de infração e embargos"],"Lei nº 6.938/1981, arts. 17 e 17-C, § 1º."),
  Org("ANA","Água dos rios da União",["Outorga federal","Rios que banham mais de um estado","Rio Grande e Rio Corrente: Inema"],"Constituição Federal, art. 20, III; Lei nº 9.984/2000, art. 4º, IV."),
  Org("Prefeitura","Impacto ambiental local",["Licença municipal","A lista vem do Conselho Estadual","Confirme o órgão certo antes"],"Lei Complementar nº 140/2011, art. 9º, XIV, a.")],fim="Não sabe por qual porta começar? A gente mostra.",nomes=v27)
novo("U","01-31",J+"31_dia-do-engenheiro-ambiental","inst",["PRODUZIR E","CONSERVAR"],"andam juntos no campo","31 de janeiro, Dia do Engenheiro Ambiental","26821809","ceu","campo florido com a mata ao fundo, sob céu azul","31 de janeiro, Dia do Engenheiro Ambiental. Nosso reconhecimento a quem cuida da água, do solo e da vegetação.",festa=1,hom=1,nomes=v27)
novo("U","02-01","2026/11/2026-11-25_renovacao-de-licenca","lic","120 DIAS","antes do vencimento: peça a renovação da licença","Assim ela fica prorrogada até a decisão do órgão.","9719117","ceu","silo na neblina, com o sol nascendo","Sua licença vai vencer? Peça a renovação 120 dias antes.",st2="Assim ela fica prorrogada até a decisão do órgão.",q=dict(yh=.80,alvo=.80,fx=.42),q_story=dict(fx=.47),q_google=dict(fx=.45,alvo=1.01),luz_google=dict(pe_ini=.52,pe_fim=.68),ky=.18,ky_story=.23,ky_google=.14,fonte="Lei Complementar nº 140/2011, art. 14, § 4º.",nomes=v27)
novo("U","02-02",F+"02_zonas-umidas","rl","50 m","é a faixa protegida da vereda, contada a partir do brejo","2 de fevereiro, Dia Mundial das Zonas Úmidas.","34300373","ceu","folhas de palmeira em leque contra o céu","Cuidar da vereda é cuidar da água do Oeste.",fonte="Lei nº 12.651/2012, art. 4º, XI.",ch="2 de fevereiro, Dia Mundial das Zonas Úmidas",nomes=v27)
novo("U","02-04",F+"04_inventario-florestal","inv","RETRATO","da vegetação da fazenda: é o inventário florestal","Árvores medidas e identificadas em parcelas, com responsável técnico e ART.","18777926","dentro","mata fechada com o sol entre os troncos","Quanto vale saber o que há na mata? O inventário mostra.",cobre=.03,larg=.94,fonte="Lei nº 6.496/1977 (ART).",nomes=v27)
novo("U","02-05",F+"05_recesso-carnaval","inst","CARNAVAL","Fechado em 08 e 09/02. Voltamos dia 10, à tarde","Bom Carnaval a todos!","2255873","dentro","girassol aberto no meio do campo florido","Recesso de Carnaval: voltamos dia 10, à tarde.",ky=.27,ky_story=.29,ky_google=.24,hom=1,ch="Bom Carnaval a todos!",nomes=v27)
novo("R","02-07","2026/12/2026-12-05_fazenda-vista-do-alto","drone","DO ALTO","A fazenda vista do alto conta muita coisa","Fotos e vídeos aéreos com drone.","34031019","ceu","vista aérea de lavoura irrigada na beira de um rio, sob céu azul com nuvens","",pb=False,oc_google=(.0,.02),nomes=v27)
novo("U","02-10",F+"10_icmbio-unidade-de-conservacao","lic","PERTO?","Fazenda perto de uma unidade de conservação tem regra própria","Confira a zona de amortecimento antes de abrir área ou licenciar.","34748273","dentro","queda d'água em um paredão de pedra, cercado de mata","Sua fazenda fica perto de uma unidade de conservação?",cobre=.02,ky_google=.27,larg=.94,fonte="Lei nº 9.985/2000; Resolução Conama nº 428/2010.",nomes=v27)
novo("S","02-10",F+"10_volta-do-carnaval","inst","VOLTAMOS","","","4766401","ceu","cavalo no pasto, com o gado ao fundo, no fim da tarde","A Ecoplan retoma o atendimento hoje, à tarde.",hom=1,lim=.09,ch="Telefone (77) 3611-2464 · WhatsApp (77) 99971-4185",nomes=v27)
novo("U","02-13",F+"13_cafir","itr","CAFIR","A fazenda também tem cadastro na Receita Federal","É obrigatório para todo imóvel rural, até para o isento de ITR.","4783420","ceu","árvore no meio do pasto dourado, no fim da tarde","Vendeu, dividiu ou herdou? O Cafir também precisa mudar.",fonte="Instrução Normativa RFB nº 2.203/2024.",nomes=v27)
novo("U","02-16",F+"16_compensacao-reserva-legal","rl","FALTA?","Falta Reserva Legal? A compensação pode resolver","Vale para o déficit que já existia em 22/07/2008.","4766371","ceu","vacas no pasto, na beira da mata","Falta Reserva Legal na fazenda? A compensação pode resolver.",fonte="Lei nº 12.651/2012, art. 66.",lim_feed=.09,oc_google=(.02,.08),nomes=v27)
novo("U","02-19",F+"19_prad","prad","PRAD","Área degradada? O projeto mostra o caminho da recuperação","Diagnóstico, plano e acompanhamento até a área se recuperar.","15070170","ceu","solo exposto com marcas em curva, sob céu azul","Do solo exposto à área recuperada.",fonte="Lei nº 12.651/2012; Instrução Normativa Ibama nº 14/2024.",nomes=v27)
novo("U","02-22",F+"22_ctf-ibama","ibama","CTF","Sua atividade está no Cadastro Técnico Federal do Ibama?","Mudou a atividade, o endereço ou o responsável? O cadastro muda junto.","17765495","ceu","pátio com carreta e monte de resíduo agrícola, sob céu azul","Sua atividade está no cadastro do Ibama?",q_google=dict(fx=.66,z=1.25),fonte="Lei nº 6.938/1981, art. 17, II; Instrução Normativa Ibama nº 13/2021.",nomes=v27)
novo("U","02-25",F+"25_licenca-municipal","lic","PREFEITURA","Quando a licença ambiental sai no município","Impacto local é com a prefeitura. Confirme o órgão antes de começar.","17765490","ceu","lavoura verde com morros secos ao fundo","Licença ambiental: prefeitura, Inema ou Ibama?",fonte="Lei Complementar nº 140/2011, art. 9º, XIV.",nomes=v27)
novo("U","02-28",F+"28_asv-supressao","asv","ASV","A máquina só entra depois da autorização","CAR, Reserva Legal e APP em ordem vêm antes do pedido.","30038317","dentro","copas de árvores do Cerrado contra o céu azul","Do pedido à autorização.",fonte="Lei nº 12.651/2012, art. 26.",nomes=v27)
POSTS.sort(key=lambda p:p["data"])
