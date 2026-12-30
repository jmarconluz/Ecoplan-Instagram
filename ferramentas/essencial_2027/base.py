# -*- coding: utf-8 -*-
from datetime import date
P=[]
S=dict(itr="ITR e Receita",ccir="Cadastros do Incra",geo="Georreferenciamento",topo="Topografia",cart="Cartório e matrícula",drone="Drone",
 imob="Consultoria imobiliária",kmz="ECOKMZ",car="CAR e CEFIR",rl="Reserva Legal e APP",agua="Outorga e poços",lic="Licenciamento",asv="Supressão de vegetação",
 inv="Inventário florestal",silv="Silvicultura",prad="Recuperação de área",ibama="Ibama",multa="Multas e embargos",cred="Crédito rural",alerta="Alertas de desmatamento",
 laudo="Laudos técnicos",fogo="Fogo e aceiros",campo="Calendário do campo",inst="Ecoplan")
FECHO=dict(itr="A gente revisa o ITR da sua fazenda.",ccir="A gente cuida dos cadastros da sua fazenda.",geo="A gente mede e certifica a sua divisa.",
 topo="A gente mede antes da máquina entrar.",cart="A gente acerta a matrícula com você.",kmz="Envie o KML e receba a análise.",car="A gente confere o CAR com você.",
 rl="A gente mostra a faixa certa no mapa.",lic="A gente cuida da licença do começo ao fim.",asv="Na dúvida, pergunte antes de ligar a máquina.",
 silv="A gente orienta do plantio ao corte.",multa="Recebeu um documento? A gente lê com você.",cred="A gente confere antes do banco.",alerta="A gente prepara o laudo do seu imóvel.",
 laudo="Diga o uso. A gente prepara o laudo.",inst="Obrigado pela confiança.")
def Lst(t,i): return dict(t="L",titulo=t,itens=i)
def Pas(t,i): return dict(t="P",titulo=t,itens=i)
def Com(t,c): return dict(t="C",titulo=t,cards=c)
def Fra(x,f): return dict(t="F",texto=x,fonte=f)
def Num(n,x,f): return dict(t="N",num=n,texto=x,fonte=f)
def Des(n,t,x): return dict(t="D",des=n,titulo=t,texto=x)
def _add(tipo,d,slug,serv,titulo,**k):
    m,dd=d.split("-"); P.append(dict(tipo=tipo,data=f"2027-{m}-{dd}",dir=f"2027/{m}/2027-{m}-{dd}_{slug}",slug=slug,serv=serv,titulo=titulo,**k))
def R(d,slug,serv,titulo,st,fala,fonte,grav=None,**k): _add("R",d,slug,serv,titulo,st=st,leg=fala,fonte=fonte,grav=grav,slides=[],apoio="",**k)
def C(d,slug,serv,titulo,apoio,st,leg,slides,fonte,**k): _add("C",d,slug,serv,titulo,apoio=apoio,st=st,leg=leg,slides=slides,fonte=fonte,**k)
def U(d,slug,serv,titulo,apoio,st,leg,fonte,**k): _add("U",d,slug,serv,titulo,apoio=apoio,st=st,leg=leg,fonte=fonte,slides=[],**k)
DIAS=["segunda-feira","terça-feira","quarta-feira","quinta-feira","sexta-feira","sábado","domingo"]
def dia(iso): return DIAS[date.fromisoformat(iso).weekday()]
