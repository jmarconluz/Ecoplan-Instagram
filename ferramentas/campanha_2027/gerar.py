# -*- coding: utf-8 -*-
# Gera as peças do padrão 2027 (nível de campanha). Uso: python3 gerar.py [MM | MM-DD ...]   SAIDA=<pasta>  FOTOS=<pasta>  SO=arte,story...
import sys,os,html,json
from pathlib import Path
import numpy as np, cv2
AQUI=Path(__file__).resolve().parent; sys.path.insert(0,str(AQUI))
import cena as CN
from cena import *
from pauta import POSTS
OUT=Path(os.environ.get("SAIDA",str(AQUI.parents[1]))); TMP=Path(os.environ.get("TMPARTE","/tmp/campanha")); TMP.mkdir(parents=True,exist_ok=True)
E=html.escape; NB="\u00a0"
CRE="CRECI-BA nº 35545 – Juliano Marcon da Luz"; URL="ecoplanambiental.com.br/#enviar-kml"
#        largura, altura, horizonte, largura das letras, altura máx. das letras, topo livre, queima do pé (início, fim)
G=dict(feed=(1080,1350,.575,.90,400,58,.50,.755),story=(1080,1920,.500,.88,430,262,.46,.60),capa=(1080,1920,.480,.88,430,282,.44,.585),google=(1200,900,.553,.84,250,128,.42,.62))
# No celular, o Google corta a imagem em 16:9: tudo o que importa fica entre y=128 e y=772. Os ajustes de altura da pauta (ky e alvo) foram feitos para a peça inteira; seg() os leva para essa faixa.
def seg(tipo,v): return v if v is None or tipo!="google" else (112+v*660)/900
_c={}
def linha(p):
    """Altura do horizonte na foto inteira (fração), calculada uma vez."""
    if p["m"] not in ("ceu","deita"): return None
    if p["f"] not in _c:
        im=foto(p["f"]); k=1100/max(im.shape[:2]); s=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); m=ceu(s,prof(s),p.get("lim",.035)); _c[p["f"]]=None if m is None else horizonte(m)[1]/s.shape[0]
    return _c[p["f"]]
def base(p,tipo):
    """Enquadra, faz o acabamento e devolve (imagem, frente, profundidade)."""
    w,h,alvo,larg,cap,topo,pi,pf=G[tipo]; im=foto(p["f"]); o=dict(p.get("q",{})); o.update(p.get("q_"+tipo,{})); pad=o.pop("pad",0); esp_pad=o.pop("espelho",False)
    if pad:   # chão escuro prolongado para baixo, para caber o assunto inteiro na vertical
        im=desce(im,pad,esp_pad); o["yh"]=(o.get("yh") or linha(p) or .5)/(1+pad)
    if p["m"] in ("ceu","deita"):
        yh=o.pop("yh",None) or linha(p) or .45; alvo=seg(tipo,o.pop("alvo")) if "alvo" in o else alvo; q=quadro(im,w,h,alvo,yh,**o)
    else: o.pop("alvo",None); o.pop("yh",None); o.pop("estica",None); q=quadro(im,w,h,**o)
    if o.get("esp"): q=q[:,::-1].copy()
    d=None if p["m"]=="chao" and not p.get("obj",.10) else prof(q); lz=dict(pe_ini=pi,pe_fim=pf); lz.update(p.get("luz",{})); lz.update(p.get("luz_"+tipo,{})); x=luz(q,**lz); return q,d,x
def cena(p,tipo,partes=False):
    """Imagem da cena. Com partes=True devolve (foto sem letras, foto com letras, máscara das letras), para animar."""
    w,h,alvo,larg,cap,topo,*_=G[tipo]; q,d,x=base(p,tipo); K=p.get("k_"+tipo) or p["k"]; K=[K] if isinstance(K,str) else K; n=max(map(len,K))
    capm=(cap*1.55 if n==1 else cap*1.18 if n<=2 else cap) if len(K)==1 else cap*(.62 if len(K)==2 else .42)
    capm*=p.get("tam_"+tipo,p.get("tam",1)); larg*=p.get("larg_"+tipo,p.get("larg",1)); script=p.get("script")
    if script: larg*=.94; capm=cap*1.1
    def let(l): return letreiro(K,w,l,capm,**(dict(ls=0,arq="MeowScript-Regular.ttf",traco=.011) if script else {}))
    M,inf=let(larg); hk=M.shape[0]; cor=p.get("cor")
    if p["m"]=="ceu":
        fr=ceu(q,d,p.get("lim_"+tipo,p.get("lim",.035)),p.get("solto",False)); fr=np.zeros((h,w),np.float32) if fr is None else fr
        if p.get("mais_perto"): fr=camada(q,d,p["mais_perto"])
        hz,_t=horizonte(fr); hz=hz if fr.any() else h*alvo; lo,lg=p.get("oc_"+tipo,p.get("oc",(.0,.03) if script else (.10,.26))); melhor=None; ac=False
        for fator in (1,.93,.86,.80,.74,.68):
            if fator<1: M,inf=let(larg*fator); hk=M.shape[0]
            y=int(min(hz+inf["cap"]*.30,h*.70)-hk+inf["des"]); ky=seg(tipo,p.get("ky_"+tipo,p.get("ky")))
            if ky is not None: y=max(topo,int(ky*h-hk/2)); ac=True; break
            while y>=topo:
                a,b=ocupa(M,inf,fr,y)
                if a<=lo and b<=lg: ac=True; break
                if melhor is None or b+a+(1-fator)*.5<melhor[0]: melhor=(b+a+(1-fator)*.5,fator,y)
                y-=6
            if ac: break
        if not ac and melhor: M,inf=let(larg*melhor[1]); y=melhor[2]; print("   letras muito cobertas:",p["data"],tipo,round(melhor[0],2),flush=True)
        if not ac and not melhor: M,inf=let(larg); hk=M.shape[0]; y=topo; print("   sem lugar para as letras, use ky:",p["data"],tipo,flush=True)
        dx=p.get("dx_"+tipo,p.get("dx"))
        if dx: M=np.roll(M,int(dx*w),1)
        T=poe(M,h,y); lum=float((x.mean(2)*T*(1-fr)).sum()/((T*(1-fr)).sum()+1e-6))
        cor=cor or ("verde" if lum>.80 else "branco")
        if cor!="verde": x=escurece(x,T,p.get("fundo",.50))
        x0=x; x=compoe(x,T,fr,cor,neb=p.get("neb",.14),brilho=p.get("brilho",.32),desf=p.get("desf",0))
    elif p["m"]=="dentro":
        y=int(seg(tipo,p.get("ky_"+tipo,p.get("ky",dict(feed=.33,story=.36,capa=.38,google=.32).get(tipo,.36))))*h-hk/2); y=max(topo,y); lim=p.get("corte")
        dx=p.get("dx_"+tipo,p.get("dx"))
        if dx: M=np.roll(M,int(dx*w),1)
        T=poe(M,h,y)
        if lim is None:
            for lim in np.arange(.97,.05,-.03):
                fr=camada(q,d,lim); a,b=ocupa(M,inf,fr,y)
                if a>=p.get("cobre",.09) or b>.5: break
        else: fr=camada(q,d,lim)
        x=escurece(x,T,p.get("fundo",.46)); x0=x; x=compoe(x,T,fr,cor or "branco",neb=p.get("neb",.12),brilho=p.get("brilho",.35),desf=p.get("desf",0))
    elif p["m"]=="chao":
        y=int(seg(tipo,p.get("ky_"+tipo,p.get("ky",dict(feed=.32,story=.36,capa=.38,google=.31).get(tipo,.36))))*h-hk/2); y=max(topo,y); T=poe(M,h,y); fr=None
        if p.get("obj",.10): r=objetos(d,p.get("obj",.10)); fr=np.clip((guiado(cinza(q),np.clip(r/.04+.5,0,1).astype(np.float32),4,6e-4)-.1)/.8,0,1)
        x=escurece(x,T,p.get("fundo",.42)); x0=x; x=pinta(x,T,fr,cor or "branco",p.get("al",.93))
    elif p["m"]=="deita":
        y0,y1,l0,l1=p.get("quad",(.60,.74,.62,.96)); T=deita(M,w,h,y0,y1,l0,l1); fr=ceu(q,d); x=pinta(x,T,None,cor or "branco",p.get("al",.93))
    if partes: return x0,x,T
    g=np.random.default_rng(1).normal(0,.0028,(h,w,1)).astype(np.float32); return (np.clip(x+g,0,1)*255).astype(np.uint8)
# ---------- páginas
CSS=f"""@font-face{{font-family:Mont;font-weight:700;src:url(file://{MARCA}/Montserrat-Bold.ttf)}}@font-face{{font-family:Mont;font-weight:600;src:url(file://{MARCA}/Montserrat-SemiBold.ttf)}}
@font-face{{font-family:Open;font-weight:400;src:url(file://{MARCA}/OpenSans-Regular.ttf)}}@font-face{{font-family:Open;font-weight:600;src:url(file://{MARCA}/OpenSans-SemiBold.ttf)}}
*{{box-sizing:border-box;margin:0;padding:0}}#p{{position:relative;overflow:hidden;font-family:Open;color:#fff;background:#000}}.bg{{position:absolute;left:0;top:0;width:100%;height:100%}}
.a{{position:absolute}}.t{{font-family:Mont;font-weight:700;line-height:1.13;letter-spacing:-.012em;text-wrap:balance;text-shadow:0 2px 18px rgba(0,0,0,.35)}}
.s{{line-height:1.38;text-wrap:balance;text-shadow:0 1px 12px rgba(0,0,0,.45)}}.f{{opacity:.80;line-height:1.35;text-shadow:0 1px 8px rgba(0,0,0,.6)}}
.l{{filter:drop-shadow(0 6px 16px rgba(0,0,0,.40));flex:none}}.li{{display:flex;align-items:center;border-top:2px solid rgba(255,255,255,.20);font-family:Mont;font-weight:600;line-height:1.2;flex:1}}
.li:last-child{{border-bottom:2px solid rgba(255,255,255,.20)}}.n{{flex:none;font-weight:700;color:#9BE08A;width:104px;letter-spacing:-.03em}}.sw{{color:#CFEFC6}}"""
LOGO=f"file://{AQUI.parents[1]}/marca/logo_ecoplan_hd.png"
def logo(w,st=""): return f'<img class="l" src="{LOGO}" style="width:{w}px;{st}">'
def nb(t):
    import re
    t=re.sub(r"(\d) (hectares|módulos|dias|anos|de janeiro|de março|meses|metros|m\b)",lambda m:m[1]+NB+m[2],t); t=t.replace("Lei nº ","Lei"+NB+"nº"+NB).replace("art. ","art."+NB).replace("arts. ","arts."+NB).replace("Oeste Baiano","Oeste"+NB+"Baiano").replace(" nº "," nº"+NB); return E(t)
def tt(t,px,st="",lin=2): return f'<div class="t fit" data-l="{lin}" style="font-size:{px}px;{st}">{nb(t)}</div>'
def ex(p,fs):
    o=""
    if p.get("serv")=="kmz": o+=f'<div class="s" style="font-size:{fs}px;margin-top:14px;font-weight:600;white-space:nowrap">Envie o KML: {URL}</div>'
    if p.get("serv")=="imob": o+=f'<div class="s" style="font-size:{int(fs*.86)}px;margin-top:14px;opacity:.9;white-space:nowrap">{CRE}</div>'
    return o
def fte(p):
    f=p.get("fonte"); return "" if not f or p["tipo"]!="U" or p.get("semfonte") else f'<div class="f" style="font-size:21px;margin-top:14px">Fonte: {nb(f)}</div>'
def h_feed(p,apoio=None,seta=False):
    a=p["a"] if apoio is None else apoio
    its="".join(f'<div class="s" style="font-size:30px;margin-top:6px">{nb(i)}</div>' for i in p.get("lista",[]))
    return f'<div class="a" style="left:62px;right:62px;bottom:50px">{tt(p["t"],p.get("px",56))}<div style="display:flex;justify-content:space-between;align-items:flex-end;gap:34px;margin-top:18px"><div style="padding-bottom:6px;min-height:150px;display:flex;flex-direction:column;justify-content:{"space-between" if (fte(p) or seta) else "flex-start"}"><div>{f"""<div class="s" style="font-size:33px">{nb(a)}</div>""" if a else ""}{its}{ex(p,27)}</div>{fte(p)}{"""<div class="s sw" style="font-size:26px;font-weight:600;margin-top:16px">Arraste para o lado&nbsp;&nbsp;→</div>""" if seta else ""}</div>{logo(286)}</div></div>'
def h_story(p,vid=False,reel=False):
    cont=not reel and p["t"][:1].islower() and not p["st"][:1].islower() and not p.get("hom")   # número ou palavra que o título completa: no Story o título vem junto
    tx=p["t"] if reel or cont else p["st"]; y=330 if reel else 352
    ch="" if reel or p.get("hom") else f'<div class="s sw" style="font-size:34px;font-weight:600;margin-top:22px">{"Assista ao vídeo de hoje no perfil." if vid else "Veja o post de hoje no perfil."}</div>'
    if p.get("ch") is not None and not reel: ch=f'<div class="s" style="font-size:34px;margin-top:22px">{nb(p["ch"])}</div>' if p["ch"] else ""
    ap=f'<div class="s" style="font-size:36px;margin-top:20px">{nb(p["a"] or (p["st"] if len(p["st"])<74 else ""))}</div>' if reel and (p["a"] or len(p["st"])<74) else ""
    if cont: ap=f'<div class="s" style="font-size:36px;margin-top:20px">{nb(p.get("st2") or p["st"])}</div>'
    return f'<div class="a" style="left:70px;right:70px;bottom:{y}px;">{tt(tx,68 if reel else 66,lin=3)}{ap}{ch}{ex(p,31)}<div style="display:flex;justify-content:{"center" if p.get("centro") else "flex-start"};margin-top:34px">{logo(330)}</div></div>'
def h_google(p):
    return f'<div class="a" style="left:54px;right:54px;bottom:128px;display:flex;justify-content:space-between;align-items:flex-end;gap:40px"><div style="flex:1;padding-bottom:4px">{tt(p["t"],46,lin=2)}{f"""<div class="s" style="font-size:27px;margin-top:12px">{nb(p["a"])}</div>""" if p["a"] and len(p["a"])<92 else ""}{ex(p,23).replace("margin-top:14px","margin-top:10px")}</div>{logo(248)}</div>'
def h_festa(p,w,h,tipo):
    b=dict(feed=52,story=360,google=128,capa=360)[tipo]; fs=dict(feed=50,story=54,google=40,capa=54)[tipo]
    return f'<div class="a" style="left:60px;right:60px;bottom:{b}px;text-align:center">{tt(p["t"],fs,lin=2)}{f"""<div class="s" style="font-size:{int(fs*.66)}px;margin-top:14px">{nb(p["a"])}</div>""" if p["a"] else ""}<div style="display:flex;justify-content:center;margin-top:{26 if tipo!="google" else 12}px">{logo(dict(feed=350,story=390,google=200,capa=390)[tipo])}</div></div>'
def miolo(p,i,n,s=None):
    """Fundo dos slides internos: a paisagem da capa continua de um slide para o outro, em faixa, e escurece onde fica o texto."""
    im=foto(p["f"]); H,W=im.shape[:2]; k=n-1; r=1080/1350; yh=linha(p); q=p.get("q",{})
    alvo=.235; yy=(q.get("yh") or yh or p.get("yf",.42)); ch=min((1-yy)*H/(1-alvo),yy*H/alvo,H)/p.get("mz",1); cw=ch*r   # mz e mx: aproxima e desloca a faixa quando um canto da foto não serve
    if cw*k>W: cw=W/k; ch=cw/r
    x0=min(max(p.get("mx",.5)*W-cw*k/2,0),W-cw*k); x=x0+(i-2)*cw; y=min(max(yy*H-alvo*ch,0),H-ch); c=CN._corta(im,x,y,cw,ch,1080,1350)
    lz=dict(p.get("luz",{})); lz.pop("topo",None); lz.update(pe=0,vin=.05); x=luz(c,**lz)
    if s and s["t"]=="O":
        x=x*(1-.30*np.clip(1-np.linspace(0,1,1350,dtype=np.float32)[:,None,None]/.24,0,1)); M,inf=letreiro([s["nome"].upper()],1080,.86,205); fr=ceu(c,prof(c)); fr=np.zeros((1350,1080),np.float32) if fr is None else fr; hz=horizonte(fr)[0] if fr.any() else 317
        y=int(min(hz+inf["cap"]*.12,360)-M.shape[0]+inf["des"])
        while y>58 and ocupa(M,inf,fr,y)[1]>.22: y-=5
        x=compoe(x,poe(M,1350,y),fr,"branco",neb=.10,brilho=.3)
    b=cv2.GaussianBlur(x,(0,0),16); yv=np.linspace(0,1,1350,dtype=np.float32)[:,None,None]; t=np.clip((yv-.17)/.20,0,1); t=t*t*(3-2*t)
    x=x*(1-t)+b*t; x=x*(1-.84*t)+np.array([30,56,12],np.float32)/255*.52*t; x=x*(1-.22*np.clip(1-yv/.12,0,1)); return (np.clip(x,0,1)*255).astype(np.uint8)
def imagem(p,s,i):
    """Slide em que a própria foto explica: nítida em cima, texto embaixo."""
    im=foto(s.get("foto") or p["f"]); q=dict(p.get("q",{})); [q.pop(k,None) for k in ("alvo","yh","estica","esp","pad","espelho")]; q.update(z=q.get("z",1)*1.25,fx=.42); c=quadro(im,1080,1350,**q)
    return (luz(c,**{**p.get("luz",{}),"pe":.90,"pe_ini":.52,"pe_fim":.72,"topo":.10})*255).astype(np.uint8)
def h_int(p,s,i,n):
    pg=f'<div class="a f" style="right:56px;top:46px;font-family:Mont;font-weight:600;font-size:27px;opacity:1;text-shadow:0 0 5px rgba(0,0,0,.9),0 0 16px rgba(0,0,0,.9)">{i}/{n}</div>'; lg=f'<div class="a" style="right:54px;bottom:44px">{logo(212)}</div>'
    if s["t"] in "LP":
        k=len(s["itens"]); fs=46 if max(map(len,s["itens"]))<=34 else 42; hh=min(640,142*k)
        it="".join(f'<div class="li" style="font-size:{fs}px">{f"""<span class="n" style="font-size:{int(fs*1.45)}px">{j}</span>""" if s["t"]=="P" else ""}<span style="text-wrap:balance">{nb(v)}</span></div>' for j,v in enumerate(s["itens"],1))
        return f'<div class="a" style="left:62px;right:62px;top:372px;height:170px;display:flex;align-items:flex-end">{tt(s["titulo"],66)}</div><div class="a" style="left:62px;right:62px;top:{582}px;height:{hh}px;display:flex;flex-direction:column">{it}</div>{pg}{lg}'+(f'<div class="a f" style="left:62px;bottom:60px;font-size:21px;width:700px">Fonte: {nb(s["fonte"])}</div>' if s.get("fonte") else "")
    if s["t"]=="C":
        cs="".join(f'<div class="li" style="flex-direction:column;align-items:flex-start;justify-content:center;gap:12px"><div style="font-family:Mont;font-weight:700;font-size:{58 if len(a)<17 else 50}px;color:#CFEFC6">{nb(a)}</div><div style="font-family:Open;font-weight:400;font-size:39px;line-height:1.32;text-wrap:balance">{nb(b)}</div></div>' for a,b in s["cards"])
        return f'<div class="a" style="left:62px;right:62px;top:362px;height:170px;display:flex;align-items:flex-end">{tt(s["titulo"],66)}</div><div class="a" style="left:62px;right:62px;top:572px;height:{560 if len(s["cards"])>2 else 480}px;display:flex;flex-direction:column">{cs}</div>{pg}{lg}'
    if s["t"]=="T":
        k=len(s["itens"]); mx=max(len(a) for a,_ in s["itens"]); it="".join(f'<div class="li" style="font-size:45px"><span style="flex:none;width:{230 if mx>2 else 120}px;font-weight:700;font-size:60px;letter-spacing:-.03em;color:#9BE08A">{E(a)}</span><span style="text-wrap:balance">{nb(b)}</span></div>' for a,b in s["itens"])
        return f'<div class="a" style="left:62px;right:62px;top:362px;height:200px;display:flex;flex-direction:column;justify-content:flex-end">{tt(s["titulo"],66,lin=1)}<div class="s" style="font-size:33px;margin-top:12px">{nb(s["nota"])}</div></div><div class="a" style="left:62px;right:62px;top:604px;height:{min(600,146*k)}px;display:flex;flex-direction:column">{it}</div>{pg}{lg}'
    if s["t"]=="I": return f'{s["svg"] and f"""<svg class="a" style="left:0;top:0" width="1080" height="1350" viewBox="0 0 1080 1350" fill="none">{s["svg"]}</svg>"""}<div class="a" style="left:62px;right:62px;bottom:60px">{tt(s["titulo"],62,lin=1)}<div style="display:flex;justify-content:space-between;align-items:flex-end;gap:40px;margin-top:16px"><div class="s" style="font-size:38px">{nb(s["texto"])}</div>{logo(212)}</div></div>{pg}'
    if s["t"]=="O":
        it="".join(f'<div class="li" style="font-size:{45 if max(map(len,s["itens"]))<34 else 42}px"><span style="text-wrap:balance">{nb(v)}</span></div>' for v in s["itens"])
        return f'<div class="a t" style="left:62px;top:480px;font-size:50px;color:#CFEFC6">{nb(s["sub"])}</div><div class="a" style="left:62px;right:62px;top:580px;height:440px;display:flex;flex-direction:column">{it}</div><div class="a f" style="left:62px;bottom:62px;font-size:21px;width:660px">Fonte: {nb(s["fonte"])}</div>{pg}{lg}'
    if s["t"]=="F": return f'<div class="a" style="left:62px;right:62px;top:440px;height:640px;display:flex;flex-direction:column;justify-content:center">{tt(s["texto"],70,"line-height:1.2",5)}{f"""<div class="f" style="font-size:27px;margin-top:34px">Fonte: {nb(s["fonte"])}</div>""" if s["fonte"] else ""}</div>{pg}{lg}'
    if s["t"]=="N":
        z=len(s["num"]); px=330 if z<=4 else 250 if z<=6 else 190 if z<=8 else 132
        return f'<div class="a" style="left:58px;right:50px;top:420px;height:700px;display:flex;flex-direction:column;justify-content:center"><div class="t" style="font-size:{px}px;line-height:1;letter-spacing:-.035em;white-space:nowrap">{nb(s["num"])}</div><div class="s" style="font-size:50px;margin-top:30px;text-wrap:balance">{nb(s["texto"])}</div><div class="f" style="font-size:29px;margin-top:30px">{nb(s["fonte"])}</div></div>{pg}{lg}'
    if s["t"]=="D":
        from desenhos27 import DE27
        return f'<div class="a" style="left:62px;right:62px;top:236px">{tt(s["titulo"],62,lin=1)}</div><svg class="a" style="left:90px;top:352px" width="900" height="620" viewBox="0 0 900 620" fill="none">{DE27[s["des"]]}</svg><div class="a s" style="left:62px;right:62px;top:1000px;font-size:38px;text-wrap:balance">{nb(s["texto"])}</div>{pg}{lg}'
def fundo_fecho(p):
    im=foto(p["f"]); q=dict(p.get("q",{})); yh=linha(p); q.pop("alvo",None); q.pop("esp",None); yh=q.pop("yh",None) or yh; q["fx"]=1-q.get("fx",.5) if abs(q.get("fx",.5)-.5)>.08 else .30; q["z"]=q.get("z",1)*1.18; q.pop("estica",None); q.pop("pad",None); q.pop("espelho",None); q.update(p.get("fecho",{}))
    c=quadro(im,1080,1350,.40,yh,**q) if yh else quadro(im,1080,1350,**q); lz=dict(p.get("luz",{})); lz.update(pe=.90,pe_ini=.20,pe_fim=.56); lz.setdefault("topo",.25); return (luz(c,**lz)*255).astype(np.uint8)
def h_fecho(p,n):
    con='<div class="s" style="font-size:40px;margin-top:26px">Fale com a Ecoplan pelo direct<br>ou pelo link do perfil.</div>'
    if p.get("tel"): con='<div style="display:flex;gap:70px;margin-top:34px"><div><div class="s sw" style="font-size:30px">Telefone</div><div class="t" style="font-size:46px;white-space:nowrap">(77) 3611-2464</div></div><div><div class="s sw" style="font-size:30px">WhatsApp</div><div class="t" style="font-size:46px;white-space:nowrap">(77) 99971-4185</div></div></div>'
    if p.get("serv")=="kmz": con=f'<div class="s" style="font-size:36px;margin-top:26px">Envie o KML direto no site:</div><div class="t" style="font-size:42px;margin-top:6px;white-space:nowrap">{URL}</div>'
    return f'<div class="a f" style="right:56px;top:46px;font-family:Mont;font-weight:600;font-size:27px;opacity:1;text-shadow:0 0 5px rgba(0,0,0,.9),0 0 16px rgba(0,0,0,.9)">{n}/{n}</div><div class="a" style="left:62px;right:62px;bottom:60px">{tt(p["fim"],76,lin=3)}{con}<div style="margin-top:44px">{logo(400)}</div></div>'
FIT="""async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=i.onerror=r})));const r=[];const P=document.getElementById('p').getBoundingClientRect();
for(const e of document.querySelectorAll('.fit')){let f=parseFloat(getComputedStyle(e).fontSize),L=+e.dataset.l,n=0;while(n++<40&&f>30&&(e.getBoundingClientRect().height>f*parseFloat(getComputedStyle(e).lineHeight)/f*L*1.04+2||e.scrollWidth>e.clientWidth+1)){f-=2;e.style.fontSize=f+'px'}if(f<40)r.push('pequeno '+f+' '+e.innerText.slice(0,40))}
for(const e of document.querySelectorAll('#p div,#p span')){if(!e.innerText||e.children.length)continue;const b=e.getBoundingClientRect();if(b.right>P.right-20||b.left<P.left+20||b.bottom>P.bottom-16||b.top<P.top+16||e.scrollWidth>e.clientWidth+3)r.push(e.innerText.slice(0,40)+' '+[b.left|0,b.top|0,b.right|0,b.bottom|0])}
const im=[...document.querySelectorAll('img.l')].map(e=>e.getBoundingClientRect());for(const e of document.querySelectorAll('.t,.s,.f')){if(!e.innerText)continue;const g=document.createRange();g.selectNodeContents(e);for(const q of g.getClientRects())for(const b of im)if(q.right>b.left+4&&q.left<b.right-4&&q.bottom>b.top+14&&q.top<b.bottom-10&&q.height<200){r.push('sobre a logo: '+e.innerText.slice(0,30));break}}
return [...new Set(r)]}"""
def pecas(p):
    """(arquivo, largura, altura, função do fundo, html)"""
    d=p["dir"]; o=[]; F=p.get("script") or p.get("festa"); N=p.get("nomes",{})
    def add(n,w,h,f,b): o.append((f"{d}/{N.get(n,n)}.jpg",w,h,f,b))
    hf=lambda t,w,h,b: h_festa(p,w,h,t) if F else b
    if p["tipo"]=="C":
        n=len(p["slides"])+2 if p["slides"] else 1
        add("slide-1" if n>1 else "capa",1080,1350,lambda:cena(p,"feed"),hf("feed",1080,1350,h_feed(p,seta=n>1)))
        for i,s in enumerate(p["slides"],2): add(f"slide-{i}",1080,1350,lambda i=i,s=s:imagem(p,s,i) if s["t"]=="I" else miolo(p,i,n,s),h_int(p,s,i,n))
        if n>1: add(f"slide-{n}",1080,1350,lambda:fundo_fecho(p),h_fecho(p,n))
    elif p["tipo"]=="R": add("capa",1080,1920,lambda:cena(p,"capa"),h_story(p,reel=True))
    elif p["tipo"]=="U": add("arte",1080,1350,lambda:cena(p,"feed"),hf("feed",1080,1350,h_feed(p)))
    if p.get("st"): add("story",1080,1920,lambda:cena(p,"story"),hf("story",1080,1920,h_story(p,p["tipo"]=="R")))
    if p["tipo"]!="S" and not p.get("semgoogle"): add("google",1200,900,lambda:cena(p,"google"),hf("google",1200,900,h_google(p)))
    if p["tipo"]=="R" and p.get("pb",True):
        add("plano-b_arte",1080,1350,lambda:cena(p,"feed"),h_feed(p,apoio="" if p.get("serv")=="kmz" else (p["a"] or p["st"]))); add("plano-b_story",1080,1920,lambda:cena(p,"story"),h_story(p))
    return [x for x in o if not p.get("so") or any(Path(x[0]).stem.startswith(s) for s in p["so"])]
def roda(lista,so=()):
    """Gera as peças da lista. so = começo dos nomes das peças (vazio = todas). Devolve os avisos."""
    from playwright.sync_api import sync_playwright
    tot=0; av=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome"),args=["--no-sandbox","--allow-file-access-from-files"]); pg=b.new_page(viewport=dict(width=1200,height=1920)); (TMP/"p.html").write_text("<!doctype html><meta charset=utf-8><div id=p></div>"); pg.goto(f"file://{TMP}/p.html"); pg.add_style_tag(content=CSS)
        for p in lista:
            feito={}
            for arq,w,h,f,bd in pecas(p):
                nm=Path(arq).stem
                if so and not any(nm.startswith(s) for s in so): continue
                ch=(p["data"],"story") if "story" in nm else (p["data"],nm)
                try:
                    if ch not in feito: feito[ch]=f()
                    t=TMP/f"{os.getpid()}_bg.jpg"; cv2.imwrite(str(t),feito[ch],[cv2.IMWRITE_JPEG_QUALITY,97]); tot+=1
                    pg.evaluate("([h,w,a])=>{const p=document.getElementById('p');p.style.width=w+'px';p.style.height=a+'px';p.innerHTML=h}",[f'<img class="bg" src="file://{t}?{tot}">'+bd,w,h]); r=pg.evaluate(FIT)
                    s=OUT/arq; s.parent.mkdir(parents=True,exist_ok=True); pg.locator("#p").screenshot(path=str(s),type="jpeg",quality=int(os.environ.get("Q","88")))
                    if r: av.append((arq,r[:3])); print("AVISO",arq,r[:3],flush=True)
                except Exception as e: av.append((arq,repr(e)[:300])); print("ERRO",arq,repr(e)[:300],flush=True)
        b.close()
    print("imagens:",tot); return av
if __name__=="__main__":
    sel=[a for a in sys.argv[1:]]; so=[s for s in os.environ.get("SO","").split(",") if s]; pt=os.environ.get("PARTE"); lista=[p for p in POSTS if not sel or any(p["data"][5:].startswith(s) for s in sel)]
    if pt: a,b=map(int,pt.split("/")); lista=lista[a::b]
    A_MAO={"2027-01-31","2027-05-26","2027-07-28","2027-10-12","2027-12-24"}   # datas especiais refeitas em ferramentas/nivel_campanha/datas_2027 (31/12/2026): não sobrescrever
    if not os.environ.get("FORCAR"):
        fora=[p["data"] for p in lista if p["data"] in A_MAO]; lista=[p for p in lista if p["data"] not in A_MAO]
        if fora: print("Não refeitas aqui (ver ferramentas/nivel_campanha/datas_2027):",", ".join(fora))
    roda(lista,so)
