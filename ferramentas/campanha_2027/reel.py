# -*- coding: utf-8 -*-
# Reel no padrão 2027 a partir de fotos: cada cena é uma foto real com a palavra dentro dela, com aproximação lenta. Sem som (o arquivo leva uma faixa muda).
# Uso: python3 reel.py roteiro.json saida.mp4      (roteiro de exemplo: reel_do_alto.json); antes, python3 reel.py roteiro.json prova.jpg prova mostra um quadro de cada cena
# roteiro: lista de cenas {"s":segundos,"k":palavra,"f":foto,"m":"ceu|dentro|chao","t":título,"a":apoio,"q":{...}} e, no fim, {"s":2.8,"fecho":1,"f":foto,"t":título,"a":convite,"nota":"Imagens ilustrativas."}
import sys,os,json,subprocess
from pathlib import Path
import numpy as np,cv2
sys.path.insert(0,str(Path(__file__).resolve().parent)); import gerar as G
W,H,FPS,Z=1080,1920,30,1.09; BW,BH=int(W*Z)//2*2,int(H*Z)//2*2; FUSAO=.34
G.G["reel"]=(BW,BH,.44,.86,int(400*Z),int(300*Z),.44,.585)
def sobre(cenas):
    """Texto de cada cena em PNG transparente, no mesmo lugar das capas de Reel."""
    from playwright.sync_api import sync_playwright
    o=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome"),args=["--no-sandbox","--allow-file-access-from-files"]); pg=b.new_page(viewport=dict(width=W,height=H)); f=G.TMP/"reel.html"; f.write_text("<!doctype html><meta charset=utf-8><div id=p></div>"); pg.goto(f"file://{f}"); pg.add_style_tag(content=G.CSS+"html,body,#p{background:transparent!important}")
        for i,c in enumerate(cenas+[dict(logo=1,t="")]):   # a última camada é só a logo, que fica parada durante o vídeo
            fe=c.get("fecho"); tx=G.tt(c["t"],78 if fe else 68,lin=3); ap=f'<div class="s" style="font-size:{42 if fe else 36}px;margin-top:{26 if fe else 18}px">{G.nb(c.get("a",""))}</div>' if c.get("a") else ""
            no=f'<div class="f" style="font-size:26px;margin-top:22px">{G.nb(c["nota"])}</div>' if c.get("nota") else ""
            lo=f'<div style="margin-top:{44 if fe else 34}px">{G.logo(430 if fe else 330)}</div>'; h=f'<div class="a" style="left:70px;right:150px;bottom:{520 if fe else 340}px">{tx}{ap}{no}{lo if fe else ""}</div>'+("" if fe else f'<div class="a" style="left:70px;bottom:340px">{lo}</div>')
            if not fe: h=f'<div class="a" style="left:70px;right:150px;bottom:{340+218}px">{tx}{ap}</div>'
            if c.get("logo"): h=f'<div class="a" style="left:70px;bottom:340px">{G.logo(330)}</div>'
            pg.evaluate("([h,w,a])=>{const p=document.getElementById('p');p.style.width=w+'px';p.style.height=a+'px';p.innerHTML=h}",[h,W,H]); r=pg.evaluate(G.FIT); s=G.TMP/f"sobre_{i}.png"; pg.screenshot(path=str(s),omit_background=True); a=cv2.imread(str(s),cv2.IMREAD_UNCHANGED).astype(np.float32); o.append((a[...,:3],a[...,3:]/255))
            if r: print("AVISO cena",i,r[:3],flush=True)
        b.close()
    return o
def suave(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def monta(cenas,sai,prova=False):
    S=sobre(cenas); P=[]
    for c in cenas:
        p=dict(tipo="R",data="0000-00-00",a="",st="",slides=[]); p.update(c)
        if c.get("fecho"):
            q=G.quadro(G.foto(c["f"]),BW,BH,c.get("alvo",.34),c.get("yh") or G.linha({**p,"m":"ceu"}),**c.get("q",{})); x=G.luz(q,**{**dict(pe=.93,pe_ini=.16,pe_fim=.46,topo=.12),**c.get("luz",{})}); P.append((x*255,x*255,None))
        else: x0,x1,T=G.cena(p,"reel",partes=True); P.append((x0*255,x1*255,T))
        print("cena pronta:",c.get("k") or c["t"],flush=True)
    if not prova: tmp=str(sai)+".parte.mp4"; ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-shortest","-c:v","libx264","-preset","medium","-crf","17","-pix_fmt","yuv420p","-profile:v","high","-movflags","+faststart","-c:a","aac","-b:a","96k",tmp],stdin=subprocess.PIPE)
    def quadro_(i,t):
        """Quadro da cena i no segundo t dela."""
        c=cenas[i]; x0,x1,T=P[i]; d=c["s"]+FUSAO; u=t/d
        if T is None or i==0: x=x1
        else:   # a palavra entra pela esquerda, como tinta no chão, ou sobe na luz do céu
            r=suave((t-.10)/.62); xs=np.linspace(0,1,BW,dtype=np.float32); w=np.clip((r*1.25-xs)/.25,0,1)[None,:,None]; x=x0+(x1-x0)*w if r<1 else x1
        z=1+(Z-1)*(u if i%2==0 else 1-u); lw,lh=BW/z,BH/z; cx,cy=BW*(.5+.012*np.sin(i*2.1)),BH*.46; ax=min(max(cx-lw/2,0),BW-lw); ay=min(max(cy-lh/2,0),BH-lh); M=np.float32([[W/lw,0,-ax*W/lw],[0,H/lh,-ay*H/lh]]); f=cv2.warpAffine(x,M,(W,H),flags=cv2.INTER_LINEAR if z<Z*.999 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
        cor,al=S[i]; k=1. if i==0 else suave((t-.22)/.45); dy=int(round((1-k)*16)); al_=np.roll(al,dy,0)*k if dy else al*k; co=np.roll(cor,dy,0) if dy else cor
        return f*(1-al_)+co*al_
    def marca(q,k): return q if k<=0 else q*(1-S[-1][1]*k)+S[-1][0]*S[-1][1]*k
    if prova:   # folha com um quadro de cada cena, para olhar antes de gerar o vídeo
        o=[marca(quadro_(0,0.),1)]+[marca(quadro_(i,c["s"]*.6),0 if c.get("fecho") else 1) for i,c in enumerate(cenas)]; cv2.imwrite(str(sai),np.hstack([np.clip(q,0,255).astype(np.uint8) for q in o]),[1,90]); print("prova",sai); return
    n=0
    for i,c in enumerate(cenas):
        N=int(round(c["s"]*FPS)); nf=int(FUSAO*FPS)
        for j in range(N):
            t=j/FPS+(FUSAO if i else 0); q=quadro_(i,t)
            b=0.
            if i<len(cenas)-1 and j>=N-nf: b=suave((j-(N-nf)+1)/(nf+1)); q=q*(1-b)+quadro_(i+1,(j-(N-nf))/FPS)*b
            q=marca(q,0. if cenas[i].get("fecho") else 1-b if i+1<len(cenas) and cenas[i+1].get("fecho") else 1.)
            ff.stdin.write(np.clip(q,0,255).astype(np.uint8).tobytes()); n+=1
    ff.stdin.close(); assert ff.wait()==0; os.replace(tmp,sai); print("quadros",n,"segundos",round(n/FPS,2),sai)
if __name__=="__main__":
    if len(sys.argv)<3: sys.exit("Uso: python3 reel.py roteiro.json saida.mp4")
    monta(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")),Path(sys.argv[2]),prova=len(sys.argv)>3)
