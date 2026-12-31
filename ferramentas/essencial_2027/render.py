# -*- coding: utf-8 -*-
import sys,os,re,html
from pathlib import Path
AQUI=Path(__file__).resolve().parent; sys.path.insert(0,str(AQUI))
from base import P,S,FECHO,dia
import c1,c2,c3
from desenhos import ic,DE
from playwright.sync_api import sync_playwright
OUT=os.environ.get("SAIDA",str(AQUI.parents[1]))   # raiz do repositório, ou outra pasta em SAIDA
FO="file://"+str(AQUI/"fotos")+"/%02d.jpg"
LG='<img class="abs" src="logo3x.png" style="width:%dpx;%s">'
E=html.escape
# desenho (ícone) das peças sem foto
ICO={"10-29":"refaz","03-18":"porteira","05-03":"divide","04-08":"relogio","04-29":"chama","07-16":"embargo","11-12":"refaz","11-29":"lupa","03-03":"satelite","03-05":"celular","03-09":"sobre","03-25":"relatorio","03-30":"represa","04-02":"tela","04-05":"quatro","04-20":"calendario","05-11":"gota","05-17":"divide","05-24":"doc",
"05-26":"cidade","06-04":"relatorio","06-10":"pergunta","06-14":"chama","06-18":"tanque","06-25":"soja","07-05":"duas","07-19":"docs","07-30":"nascente","08-03":"refaz","08-06":"chama","08-09":"docs",
"08-12":"equipe","08-16":"embargo","08-18":"sino","08-20":"relevo","08-27":"porteira","09-02":"silo","09-14":"lupa","09-20":"algodao","09-29":"relogio","10-08":"soja","10-14":"mapa","10-20":"tempo",
"10-26":"caminhao","11-01":"refaz","11-16":"banco","11-19":"algodao","12-03":"alerta","12-07":"calendario","12-10":"represa","12-16":"porteira","12-20":"banco","12-28":"numeros","12-30":"calendario"}
ICS={"03-12":"docs","03-15":"doc","03-18":"porteira","03-22":"gota","04-08":"relogio","04-12":"docs","04-14":"relevo","04-16":"drone","04-23":"pergunta","04-26":"lupa","04-29":"chama","05-03":"divide","05-05":"nascente","05-07":"relatorio","05-14":"divide","05-20":"docs","05-28":"soja","06-01":"satelite","06-07":"feira","06-16":"equipe","06-22":"gota","06-28":"mapa","07-01":"banco","07-07":"calendario","07-09":"drone","07-13":"doc","07-16":"embargo","07-22":"lupa","07-26":"pergunta","07-28":"soja","08-24":"mapa","08-30":"docs","09-06":"caminhao","09-08":"chuva","09-10":"nascente","09-17":"porteira","09-23":"gota","09-27":"satelite","10-01":"docs","10-05":"pergunta","10-12":"soja","10-18":"numeros","10-22":"relevo","11-04":"chuva","11-08":"satelite","11-10":"numeros","11-12":"refaz","11-22":"doc","11-25":"tempo","11-29":"lupa","12-01":"numeros","12-13":"pergunta","12-24":"chuva"}
def tam(txt,a):            # tamanho inicial pelo comprimento
    n=len(txt)
    for lim,px in a:
        if n<=lim: return px
    return a[-1][1]
def fit(cls,txt,px,st=""): txt=txt.replace(" equipe de "," equipe\u00a0de "); return f'<div class="{cls} fit" style="font-size:{px}px;{st}">{E(txt)}</div>'
def rot(p): return f'<div class="rot">{E(S[p["serv"]])}</div>'
def setas(cor="#BFE5B3"): return f'<div class="abs pag" style="right:76px;top:104px;display:flex;align-items:center;gap:16px">Arraste <svg width="54" height="24" viewBox="0 0 54 24" fill="none" stroke="#4CBD38" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12h46M39 3l10 9-10 9"/></svg></div>'
OP={18:"40% 60%",38:"60% 50%",44:"50% 60%",5:"50% 30%",12:"50% 70%",13:"50% 62%",61:"50% 60%"}
def foto_fundo(n,g,h="68%"): return f'<img class="foto" src="{FO%n}" style="height:{h};object-position:{OP.get(n,"50% 50%")}"><div class="gr" style="background:{g}"></div>'
G45="linear-gradient(180deg,rgba(0,61,28,.55) 0%,rgba(0,61,28,.03) 14%,rgba(0,61,28,.0) 26%,rgba(0,61,28,.60) 46%,rgba(0,61,28,.93) 58%,#003D1C 67%)"
CRE="CRECI-BA nº 35545 – Juliano Marcon da Luz"
def cre(p,st=""): return f'<div class="ap" style="font-size:30px;{st}">{CRE}</div>' if p["serv"]=="imob" else ""
def url(p,fs=43,mt=40): return f'<div style="margin-top:{mt}px;background:#EAF5EC;border-radius:20px;padding:26px 34px;color:#005C2A;align-self:flex-start"><div style="font-size:{int(fs*.8)}px;color:#222">Envie o KML direto no site</div><div class="t" style="font-size:{fs}px;margin-top:6px;white-space:nowrap">ecoplanambiental.com.br/#enviar-kml</div></div>' if p["serv"]=="kmz" else ""
def capa(p,w=1080,h=1350):
    a=p.get("apoio") or (p["leg"].split(".")[0] if False else "")
    seta=setas() if p["tipo"]=="C" and p["slides"] else ""
    if p.get("foto") is not None:
        num=f'<div class="t" style="font-size:210px;line-height:.95;margin-top:8px">{p["num"]}</div>' if p.get("num") else ""
        tit=p["rot"] if p.get("num") else p["titulo"]
        px=78 if p.get("num") else tam(tit,[(34,98),(48,90),(62,82),(200,74)])
        return "ft esc",foto_fundo(p["foto"],G45)+seta+f'<div class="abs box" style="left:76px;right:76px;bottom:70px"><div>{rot(p)}</div>{num}{fit("t",tit,px,"margin-top:20px")}{url(p,43,26) if p.get("pb") else ""}<div style="display:flex;align-items:flex-end;justify-content:space-between;gap:40px;margin-top:28px;min-height:150px"><div class="ap" style="font-size:40px;padding-bottom:6px">{E(a)}{f'<div style="font-size:27px;margin-top:10px;white-space:nowrap">{CRE}</div>' if p.get("pb") and p["serv"]=="imob" else ""}</div><img src="logo3x.png" style="width:236px;flex:none"></div></div>'
    if p.get("num"):   # dado grande sem foto
        return "cla",f'<div class="abs" style="left:86px;top:110px">{rot(p)}</div><div class="abs" style="right:80px;top:80px;width:210px;height:210px">{ic(ICO[p["data"][5:]],"#007A38","#4CBD38",3)}</div><div class="abs t fit1" style="left:80px;top:430px;width:920px;font-size:210px;color:#005C2A;white-space:nowrap">{E(p["num"])}</div><div class="abs" style="left:86px;right:120px;top:700px;font-size:62px;line-height:1.35">{E(p["rot"])}</div><div class="abs fon" style="left:86px;bottom:84px;width:600px">Fonte: {E(p["fonte"] or "")}</div>'+LG%(270,"right:72px;bottom:60px")
    if p.get("itens"):
        its="".join(f'<div class="li" style="font-size:{50 if max(map(len,p["itens"]))<36 else 44}px;flex:1"><i></i><span>{E(i)}</span></div>' for i in p["itens"])
        return "bra",f'<div class="abs eco" style="left:0;right:0;top:0;height:470px"></div><div class="abs eco box" style="left:86px;right:300px;top:84px;height:330px;justify-content:center">{rot(p)}{fit("t",p["titulo"],tam(p["titulo"],[(40,72),(60,64),(200,56)]),"margin-top:26px")}</div><div class="abs" style="right:76px;top:96px;width:190px;height:190px">{ic(ICO[p["data"][5:]])}</div><div class="abs box" style="left:86px;right:86px;top:500px;height:600px">{its}</div><div class="abs fon" style="left:86px;bottom:84px;width:600px">{("Fonte: "+E(p["fonte"])) if p.get("fonte") else ""}</div>'+LG%(270,"right:72px;bottom:56px")
    px=tam(p["titulo"],[(34,104),(48,94),(62,86),(200,78)])
    des=ICO[p["data"][5:]]
    return "esc",LG%(330,"left:66px;top:66px")+seta+f'<div class="abs" style="right:84px;top:236px;width:330px;height:330px;opacity:.95">{ic(des)}</div><div class="abs box" style="left:86px;right:86px;bottom:92px"><div class="fil"></div>{fit("t",p["titulo"],px,"margin-top:56px;max-height:520px")}<div class="ap" style="font-size:44px;margin-top:34px">{E(a)}</div>{url(p,43,10)+cre(p,"margin-top:14px") if p.get("pb") else ""}<div class="fon" style="margin-top:56px;font-size:36px">Barreiras-BA · Oeste Baiano</div></div>'
def interno(p,s,i,n):
    pag=f'<div class="abs pag" style="left:86px;bottom:88px">{i} de {n}</div>'; lg=LG%(230,"right:76px;bottom:58px")
    if s["t"] in "LP":
        k=len(s["itens"]); mx=max(map(len,s["itens"])); fs=56 if mx<=30 else 50 if mx<=36 else 46
        hh=min(720,170*k) if s["t"]=="P" else min(700,150*k)
        corpo="".join((f'<div class="li" style="font-size:{fs}px;flex:1"><i></i><span>{E(x)}</span></div>' if s["t"]=="L" else f'<div class="pa" style="font-size:{fs}px;flex:1"><b>{j+1}</b><span>{E(x)}</span></div>') for j,x in enumerate(s["itens"]))
        return "bra",f'<div class="abs eco box" style="left:0;right:0;top:0;height:330px;padding:0 86px;justify-content:center">{fit("t",s["titulo"],72)}</div><div class="abs box" style="left:86px;right:86px;top:{390 if s["t"]=="L" else 390}px;height:{hh}px">{corpo}</div>{pag}{lg}'
    if s["t"]=="C":
        cs="".join(f'<div class="card box" style="flex:1;justify-content:center"><div class="t" style="font-size:{50 if len(a)>16 else 58}px;color:#005C2A">{E(a)}</div><div style="font-size:44px;line-height:1.36;margin-top:16px">{E(b)}</div></div>' for a,b in s["cards"])
        return "cla",f'<div class="abs" style="left:86px;right:86px;top:100px"><div class="fil"></div>{fit("t",s["titulo"],70,"margin-top:40px;color:#005C2A")}</div><div class="abs box" style="left:86px;right:86px;top:340px;height:790px;gap:34px">{cs}</div>{pag}{lg}'
    if s["t"]=="F":
        return "esc",f'<div class="abs box" style="left:86px;right:86px;top:120px;bottom:240px;justify-content:center"><div class="fil"></div>{fit("t",s["texto"],80,"margin-top:56px;font-weight:600;line-height:1.24")}<div class="fon" style="margin-top:44px;font-size:34px">{("Fonte: "+E(s["fonte"])) if s["fonte"] else ""}</div></div>{pag}{lg}'
    if s["t"]=="N":
        px=330 if len(s["num"])<=4 else 200 if len(s["num"])<10 else 150
        return "cla",f'<div class="abs" style="left:86px;top:110px">{rot(p)}</div><div class="abs t fit1" style="left:80px;top:250px;width:930px;font-size:{px}px;color:#005C2A;white-space:nowrap;line-height:1.1">{E(s["num"])}</div><div class="abs" style="left:86px;right:100px;top:{250+px+50}px;font-size:58px;line-height:1.36">{E(s["texto"])}</div><div class="abs fon" style="left:86px;right:86px;bottom:210px;font-size:38px">{E(s["fonte"])}</div>{pag}{lg}'
    if s["t"]=="D":
        return "cla",f'<div class="abs" style="left:86px;right:86px;top:96px"><div class="fil"></div>{fit("t",s["titulo"],68,"margin-top:36px;color:#005C2A")}</div><svg class="abs" style="left:90px;top:300px" width="900" height="620" viewBox="0 0 900 620" fill="none">{DE[s["des"]]}</svg><div class="abs" style="left:86px;right:86px;top:955px;font-size:44px;line-height:1.38">{E(s["texto"])}</div>{pag}{lg}'
FIM={"03-03":"A gente confere o CAR com você.","03-09":"A gente compara as medições e mostra a saída.","03-15":"Diga o uso. A gente prepara o laudo.","03-30":"A gente mostra a faixa certa no mapa.","04-05":"A gente confere os quatro números com você.","04-14":"A gente marca a linha antes da máquina entrar.","04-20":"A gente acompanha as condicionantes com você.","04-26":"A gente comprova o valor da sua terra.","05-03":"A gente calcula e confere antes do banco.","05-24":"A gente emite e confere o seu CCIR.","06-01":"A gente prepara o laudo do seu imóvel.","06-28":"A gente organiza a origem da sua safra.","07-05":"A gente revisa o ITR da sua fazenda.","07-19":"A gente lê a matrícula com você.","07-26":"Na dúvida, pergunte antes de ligar a máquina.","08-03":"A gente cuida da licença do começo ao fim.","08-16":"Recebeu um documento? A gente lê com você.","08-30":"A gente acerta a terra da família no papel.","09-14":"A gente monta a resposta para o banco.","10-18":"Vamos cuidar da próxima licença?","10-20":"A gente mede e certifica a sua divisa.","11-01":"A gente revisa a declaração antes da Receita.","11-08":"Envie o KML e receba a análise.","11-22":"A gente orienta do plantio ao corte.","11-29":"A gente mostra o valor e o método.","12-07":"A gente confere as suas datas de 2028.","12-20":"A gente confere o seu imóvel no começo do ano."}
def fecho(p,n):
    ex='<div style="margin-top:46px"><div class="ap" style="font-size:34px">Telefone</div><div class="t" style="font-size:62px">(77) 3611-2464</div><div class="ap" style="font-size:34px;margin-top:24px">WhatsApp</div><div class="t" style="font-size:62px">(77) 99971-4185</div></div>' if p.get("tel") else '<div class="ap" style="font-size:46px;margin-top:36px">Fale com a Ecoplan pelo direct<br>ou pelo link do perfil.</div>'
    if p["serv"]=="kmz": ex='<div style="margin-top:46px;background:#EAF5EC;border-radius:22px;padding:34px 40px;color:#005C2A"><div style="font-size:36px;color:#222">Envie o KML direto no site</div><div class="t" style="font-size:39px;margin-top:10px;white-space:nowrap">ecoplanambiental.com.br/#enviar-kml</div></div>'
    return ("eco" if int(p["data"][5:7])%2 else "esc"),LG%(390,"left:66px;top:96px")+f'<div class="abs box" style="left:86px;right:86px;bottom:200px"><div class="fil"></div>{fit("t",FIM.get(p["data"][5:],FECHO[p["serv"]]),84,"margin-top:52px")}{ex}</div><div class="abs pag" style="left:86px;bottom:88px">{n} de {n}</div><div class="abs fon" style="right:86px;bottom:88px;font-size:32px">Barreiras-BA · Oeste Baiano</div>'
def story(p,k):
    kz=p["serv"]=="kmz"; k=0 if kz else k
    st=p["st"]; px=tam(st,[(30,116),(45,104),(60,94),(200,84)]); im=ic(ICO.get(p["data"][5:]) or ICS[p["data"][5:]],"#007A38" if k else "#DDEBE1")
    tag=f'<div style="font-size:38px;line-height:1.4;margin-top:44px">{"Assista ao vídeo de hoje no perfil." if p["tipo"]=="R" else "Veja o post de hoje no perfil."}</div>' if not p.get("hom") else ""
    ico=f'<div class="abs" style="left:78px;top:290px;width:260px;height:260px">{im}</div>'
    if k: return "cla",ico+f'<div class="abs box" style="left:86px;right:86px;top:600px;height:760px;justify-content:center">{rot(p)}{fit("t",st,px,"margin-top:34px;color:#005C2A;max-height:560px")}{tag}{cre(p,"margin-top:26px;color:#5C6660")}</div>'+LG%(330,"left:66px;bottom:360px")
    return "esc",ico+f'<div class="abs box" style="left:86px;right:86px;top:{560 if kz else 600}px;height:{770 if kz else 760}px;justify-content:center"><div class="fil"></div><div style="margin-top:44px">{rot(p)}</div>{fit("t",st,px,"margin-top:30px;max-height:560px")}<div class="ap">{tag}</div>{url(p)}{cre(p,"margin-top:26px")}</div>'+LG%(330,"left:66px;bottom:%dpx"%(330 if kz else 360))
def reel(p):
    px=tam(p["titulo"],[(34,112),(48,102),(62,94),(200,84)])
    v='<div style="display:flex;align-items:center;gap:18px" class="pag"><svg width="46" height="46" viewBox="0 0 46 46"><circle cx="23" cy="23" r="21" fill="none" stroke="#4CBD38" stroke-width="4"/><path d="M18 14l14 9-14 9z" fill="#4CBD38"/></svg>'+E(S[p["serv"]] if p["serv"]!="inst" else "Vídeo")+'</div>'
    if p.get("foto") is not None:
        g="linear-gradient(180deg,rgba(0,61,28,.12) 0%,rgba(0,61,28,.0) 22%,rgba(0,61,28,.60) 42%,rgba(0,61,28,.93) 56%,#003D1C 65%)"
        return "ft esc",foto_fundo(p["foto"],g)+f'<div class="abs box" style="left:86px;right:86px;top:760px;height:700px;justify-content:flex-end">{v}{fit("t",p["titulo"],px,"margin-top:30px;max-height:460px")}<div class="ap" style="font-size:42px;margin-top:28px">{E(p["st"] if len(p["st"])<62 and p["serv"]!="kmz" else "")}</div>{url(p,43,8)}{cre(p,"margin-top:18px")}</div>'+LG%(300,"right:76px;bottom:250px")
    return ("eco" if int(p["data"][8:])%2 else "esc"),LG%(330,"left:66px;top:300px")+f'<div class="abs" style="right:84px;top:420px;width:340px;height:340px">{ic(ICO[p["data"][5:]])}</div><div class="abs box" style="left:86px;right:86px;top:800px;height:660px;justify-content:center"><div class="fil"></div><div style="margin-top:40px">{v}</div>{fit("t",p["titulo"],px,"margin-top:28px;max-height:460px")}<div class="ap" style="font-size:42px;margin-top:28px">{E(p["st"] if len(p["st"])<62 and p["serv"]!="kmz" else "")}</div>{url(p)}{cre(p,"margin-top:18px")}</div>'
def google(p):
    t=(p["num"]+" "+p["rot"]) if p.get("num") else p["titulo"]; a=p.get("apoio") or ""
    px=tam(t,[(34,76),(48,68),(62,62),(200,56)])
    if p.get("foto") is not None:
        return "esc",f'<img class="abs" src="{FO%p["foto"]}" style="right:0;top:0;width:560px;height:900px;object-fit:cover"><div class="abs" style="right:440px;top:0;width:120px;height:900px;background:linear-gradient(90deg,#003D1C,rgba(0,61,28,0))"></div><div class="abs box" style="left:64px;top:70px;width:590px;height:560px;justify-content:center"><div class="fil" style="width:110px;height:12px"></div>{fit("t",t,px,"margin-top:36px;max-height:400px")}<div class="ap" style="font-size:32px;margin-top:22px">{E(a) if len(a)<90 else ""}</div>{cre(p,"margin-top:14px;font-size:26px")}</div>'+LG%(250,"left:50px;bottom:48px")
    return "esc",f'<div class="abs" style="right:70px;top:70px;width:270px;height:270px">{ic(ICO[p["data"][5:]])}</div>'+LG%(260,"left:50px;top:52px")+f'<div class="abs box" style="left:64px;right:64px;bottom:64px"><div class="fil" style="width:110px;height:12px"></div>{fit("t",t,px+14,"margin-top:34px;max-height:360px")}<div class="ap" style="font-size:36px;margin-top:22px">{E(a)}</div>{cre(p,"margin-top:10px;font-size:26px")}</div>'
JS="""([c,h,w,a])=>{const p=document.getElementById('p');p.className=c;p.style.width=w+'px';p.style.height=a+'px';p.innerHTML=h;}"""
FIT="""async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=i.onerror=r})));
const r=[];const P=document.getElementById('p').getBoundingClientRect();
for(const e of document.querySelectorAll('.fit')){let f=parseFloat(getComputedStyle(e).fontSize),n=0;const mh=parseFloat(getComputedStyle(e).maxHeight)||1e9;const par=e.parentElement;
 while(n++<40&&f>40&&(e.scrollHeight>mh+2||e.scrollWidth>e.clientWidth+1||(par.style.height&&par.scrollHeight>par.clientHeight+2))){f-=3;e.style.fontSize=f+'px'}}
for(const e of document.querySelectorAll('.fit1')){let f=parseFloat(getComputedStyle(e).fontSize);while(f>60&&e.scrollWidth>e.clientWidth+1){f-=6;e.style.fontSize=f+'px'}}
for(const e of document.querySelectorAll('#p div,#p span')){if(!e.innerText||e.children.length)continue;const b=e.getBoundingClientRect();if(b.right>P.right-30||b.left<P.left+30||b.bottom>P.bottom-20||b.top<P.top+20||e.scrollWidth>e.clientWidth+3)r.push(e.innerText.slice(0,40)+' '+[b.left|0,b.top|0,b.right|0,b.bottom|0])}
return r}"""
SOVIDEO=("06-04","06-10","11-25")      # o assunto só funciona em vídeo: sem plano B
def plano_b(p,idx):
    # se o vídeo não for gravado, o Reel sai como imagem única, com estas duas peças
    if p["tipo"]!="R" or p["data"][5:] in SOVIDEO: return []
    q=dict(p,tipo="U",pb=1,apoio="" if p["serv"]=="kmz" else p["st"])
    return [("plano-b_arte",1080,1350,capa(q)),("plano-b_story",1080,1920,story(q,idx%2))]
def pecas(p,idx):
    d=p["dir"]; o=[]
    if p["tipo"]=="R": o.append(("capa",1080,1920,reel(p)))
    elif p["tipo"]=="C":
        n=len(p["slides"])+2
        if not p["slides"]: n=1
        o.append(("slide-1" if n>1 else "capa",1080,1350,capa(p)))
        for i,s in enumerate(p["slides"],2): o.append((f"slide-{i}",1080,1350,interno(p,s,i,n)))
        if n>1: o.append((f"slide-{n}",1080,1350,fecho(p,n)))
    else: o.append(("arte",1080,1350,capa(p)))
    o.append(("story",1080,1920,story(p,idx%2))); o.append(("google",1200,900,google(p))); o+=plano_b(p,idx)
    return [(f"{OUT}/{d}/{n}.jpg",w,h,c,b) for n,w,h,(c,b) in o]
if __name__=="__main__":
    if os.environ.get("DESENHO_ANTERIOR")!="sim": sys.exit("Este é o desenho anterior (Essencial) e gravaria por cima das artes novas. As artes de 2027 saem de ../campanha_2027/gerar.py.")
    sel=sys.argv[1:]; av=0; tot=0
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"]); pg=b.new_page(viewport=dict(width=1200,height=1920)); pg.goto("file://"+str(AQUI/"base.html"))
        for idx,p in enumerate(P):
            if sel and not any(p["data"][5:].startswith(s) for s in sel): continue
            for f,w,h,c,bd in pecas(p,idx):
                os.makedirs(os.path.dirname(f),exist_ok=True); pg.evaluate(JS,[c,bd,w,h]); r=pg.evaluate(FIT)
                pg.locator("#p").screenshot(path=f,type="jpeg",quality=90); tot+=1
                if r: av+=1; print(f.replace(OUT+"/",""),r[:3])
        b.close()
    print("imagens:",tot,"avisos:",av)
