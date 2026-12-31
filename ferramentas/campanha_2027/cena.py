# -*- coding: utf-8 -*-
# Cena de campanha: foto real na tela inteira e letras gigantes DENTRO da cena.
# modo "ceu"    letras de pé atrás do horizonte, das árvores e das máquinas (recorte por mapa de profundidade)
# modo "dentro" letras no meio da lavoura ou da mata: o que está mais perto passa na frente
# modo "chao"   vista de cima: letras pintadas no talhão, com a textura da lavoura aparecendo
# modo "deita"  letras deitadas no campo, em perspectiva
import os,subprocess,functools
from pathlib import Path
import numpy as np, cv2
from PIL import Image,ImageDraw,ImageFont
A=Path(__file__).resolve().parent; MARCA=A.parents[1]/"marca"/"fontes"
FOT=Path(os.environ.get("FOTOS",A/"fotos")); MOD=os.environ.get("MODELO_PROF",str(A/"depth_anything_v2_vitb.onnx"))
# modelo: https://github.com/fabio-sim/Depth-Anything-ONNX/releases/download/v2.0.0/depth_anything_v2_vitb.onnx
CORES=dict(branco=(1.0,.995,.97),ouro=(1.0,.88,.56),verde=(.0,.20,.095),claro=(.94,1.0,.86))
def _ra(x0,y0,x1,y1): return (.2+.8*x0/1000,.25+.65*y0/541,.2+.8*x1/1000,.25+.65*y1/541)
def _rb(x0,y0,x1,y1,*c): return (x0/1000,.4+.55*(y0-541)/366,x1/1000,.4+.55*(y1-541)/366,*[v/1000 for v in c])
def _pol(x0,y0,lx,ly,w,h): return lambda *p: tuple((x0+lx*x/w,y0+ly*y/h) for x,y in p)   # recorte da foto em que os pontos foram marcados
_rc=_pol(.34,.36,.30,.20,1200,533); _rd=_pol(.79,.47,.20,.17,1200,680); _re=_pol(.54,.50,.16,.23,1000,807)
LIMPA={"40650621":[_rc((258,292),(272,222),(425,184),(500,168),(560,160),(568,193),(640,180),(650,224),(560,250),(440,277),(294,328)),_rc((740,178),(940,141),(980,136),(988,194),(900,206),(756,219)),_rc((838,248),(950,240),(952,276),(840,284)),_rc((688,328),(808,320),(812,354),(796,400),(704,398)),_ra(870,160,900,184)],
"9719121":[(.7985,.380,.8645,.4245,-.074)],
"31226932":[_rd((664,126),(768,90),(774,74),(802,72),(810,80),(893,66),(899,79),(808,112),(796,128),(770,124),(690,136)),_rd((568,175),(660,177),(660,205),(570,203)),_rd((966,187),(1003,187),(1003,213),(966,211)),_rd((758,543),(856,545),(856,574),(757,574)),_rd((163,173),(234,177),(234,206),(163,199)),((.866,.417),(.882,.417),(.882,.433),(.866,.433))],
"19327950":[_re((412,106),(526,104),(528,154),(412,156)),_re((472,474),(630,472),(630,512),(472,514)),_re((386,532),(612,528),(614,574),(388,580)),_re((434,580),(584,578),(586,616),(434,618)),_re((184,670),(836,650),(838,730),(188,750)),(.386,.440,.424,.457),(.375,.472,.385,.487)],
"31226927":[(.5285,.5160,.5425,.5345),(.6680,.4960,.6885,.5110),(.6105,.4905,.6255,.5045)],
"2889440":[_rb(284,640,368,672),_rb(614,603,668,613,52),_rb(720,602,752,613,-34)]}
def limpa(im,ref):
    H,W=im.shape[:2]
    for r in LIMPA.get(ref,[]):
        if isinstance(r[0],tuple):   # contorno justo da marca
            P=np.array([(x*W,y*H) for x,y in r]); (x0,y0),(x1,y1)=P.min(0).astype(int),P.max(0).astype(int); m=max(10,(x1-x0)//6); X0,Y0=max(0,x0-m),max(0,y0-m); a=im[Y0:y1+m,X0:x1+m]; k=min(1,420/a.shape[1]); q=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
            M=np.zeros(q.shape[:2],np.uint8); cv2.fillPoly(M,[((P-[X0,Y0])*k).round().astype(np.int32)],255); q=cv2.inpaint(q,M,4,cv2.INPAINT_TELEA); b=cv2.GaussianBlur(q,(0,0),3); w=cv2.erode(M,np.ones((7,7),np.uint8)).astype(np.float32)/255; w=cv2.GaussianBlur(w,(0,0),2)[...,None]; q=(q*(1-w)+b*w).astype(np.uint8)
            q=cv2.resize(q,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC); w=cv2.GaussianBlur(cv2.resize(M,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255,(0,0),2)[...,None]; g=np.random.default_rng(2).normal(0,1.6,a.shape[:2]).astype(np.float32)[...,None]; a[:]=np.clip(a*(1-w)+(q+g)*w,0,255).astype(np.uint8); continue
        x0,y0,x1,y1=[int(v*t) for v,t in zip(r[:4],(W,H,W,H))]; m=max(8,(x1-x0)//4)
        if len(r)>4:   # copia a textura ao lado, com a luz do lugar e borda suave
            dx=int(r[4]*W); a=im[y0:y1,x0:x1].astype(np.float32); c=im[y0:y1,x0+dx:x1+dx].astype(np.float32); f=max(3,(y1-y0)//10); w=np.zeros(a.shape[:2],np.float32); w[f:-f,f:-f]=1; w=cv2.GaussianBlur(w,(0,0),f*.5)[...,None]
            b=np.concatenate([a[:f],a[-f:]]).mean((0,1))/np.maximum(1,np.concatenate([c[:f],c[-f:]]).mean((0,1))); im[y0:y1,x0:x1]=np.clip(a*(1-w)+c*b*w,0,255).astype(np.uint8); continue
        a=im[max(0,y0-m):y1+m,max(0,x0-m):x1+m]; k=min(1,260/a.shape[1]); q=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); M=np.zeros(q.shape[:2],np.uint8); M[int(min(y0,m)*k):int((min(y0,m)+y1-y0)*k),int(min(x0,m)*k):int((min(x0,m)+x1-x0)*k)]=255
        q=cv2.inpaint(q,M,5,cv2.INPAINT_TELEA); q=cv2.resize(q,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC); w=cv2.GaussianBlur(cv2.resize(M,(a.shape[1],a.shape[0])).astype(np.float32)/255,(0,0),max(2,m/14))[...,None]; w=np.clip(w*1.6,0,1)
        g=np.random.default_rng(2).normal(0,2.2,a.shape[:2]).astype(np.float32)[...,None]; a[:]=np.clip(a*(1-w)+(q+g)*w,0,255).astype(np.uint8)
    return im
_s=None
ANTIGAS={"3385":"wood-stack-stacked-timber.jpg"}   # fotos antigas do Pexels têm outro nome de arquivo
def foto(ref):
    """ref: número do Pexels ou 'u:<código>' do Unsplash. Baixa uma vez em alta e guarda."""
    ref=str(ref)
    if ref.startswith("local:"): return _ler(str((A/ref[6:]).resolve()))
    FOT.mkdir(parents=True,exist_ok=True); p=FOT/(ref.replace("u:","u_")+".jpg")
    if not p.exists() or p.stat().st_size<20000:
        u=(f"https://images.unsplash.com/photo-{ref[2:]}?q=88&fm=jpg&w=4600&fit=max" if ref.startswith("u:") else f"https://images.pexels.com/photos/{ref}/{ANTIGAS.get(ref,f'pexels-photo-{ref}.jpeg')}?cs=srgb&fm=jpg")
        subprocess.run(["curl","-s","-f","-m","180","--retry","3","-o",str(p),u],check=True)
    return _ler(str(p),ref)
@functools.lru_cache(maxsize=2)
def _ler(p,ref=""):
    im=limpa(cv2.imread(p,cv2.IMREAD_COLOR),ref); m=max(im.shape[:2])
    if m>5000: im=cv2.resize(im,None,fx=5000/m,fy=5000/m,interpolation=cv2.INTER_AREA)
    return im
def prof(im):
    global _s
    import onnxruntime as ort
    if _s is None:
        o=ort.SessionOptions(); o.intra_op_num_threads=int(os.environ.get("FIOS","2")); _s=ort.InferenceSession(MOD,o,providers=["CPUExecutionProvider"])
    h,w=im.shape[:2]
    x=cv2.cvtColor(cv2.resize(im,(518,518),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB).astype(np.float32)/255
    x=((x-[.485,.456,.406])/[.229,.224,.225]).astype(np.float32).transpose(2,0,1)[None]
    d=np.squeeze(_s.run(None,{_s.get_inputs()[0].name:x})[0]).astype(np.float32)
    return cv2.resize((d-d.min())/(d.max()-d.min()+1e-6),(w,h),interpolation=cv2.INTER_LINEAR)
def _box(a,r): return cv2.boxFilter(a,-1,(2*r+1,2*r+1),borderType=cv2.BORDER_REFLECT)
def guiado(g,p,r,e):
    mg,mp=_box(g,r),_box(p,r); a=(_box(g*p,r)-mg*mp)/(_box(g*g,r)-mg*mg+e); b=mp-a*mg
    return np.clip(_box(a,r)*g+_box(b,r),0,1)
def cinza(im): return cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
def ceu(im,d,lim=.035,solto=False):
    """1 = frente (tudo o que não é céu), com borda fina na folhagem. None se não houver céu."""
    H,W=im.shape[:2]; s,dd=im,d
    seg=(dd<lim).astype(np.uint8); n,lb,st,_=cv2.connectedComponentsWithStats(seg,8); topo=set(np.unique(lb[:max(4,H//40)]))-{0}
    sky=np.isin(lb,list(topo))&(seg>0) if topo else np.zeros_like(seg,bool)
    if sky.mean()<.02: return None
    lab=cv2.cvtColor(s.astype(np.float32)/255,cv2.COLOR_BGR2Lab); cer=cv2.erode(sky.astype(np.uint8),np.ones((9,9),np.uint8)).astype(np.float32); R=max(24,W//18)
    den=cv2.GaussianBlur(cer,(0,0),R)+1e-4; ref=np.dstack([cv2.GaussianBlur(lab[...,i]*cer,(0,0),R)/den for i in range(3)])
    dist=np.sqrt((((lab-ref)/[1.0,.8,.8])**2).sum(2)); sig=float(np.median(dist[cer>0])) if (cer>0).any() else 5
    al=np.clip((dist-max(5,2.2*sig))/max(10,3.2*sig),0,1); k=max(21,W//34)|1
    banda=cv2.dilate(sky.astype(np.uint8),np.ones((k,k),np.uint8))-cv2.erode(sky.astype(np.uint8),np.ones((k//3|1,k//3|1),np.uint8))
    fr=np.where(banda>0,al,1-sky.astype(np.float32)).astype(np.float32)
    fr=np.where(cv2.erode((1-sky.astype(np.uint8)),np.ones((k,k),np.uint8))>0,1,fr).astype(np.float32)
    m=guiado(cinza(im),fr,2,1e-4)
    b=(m>.5).astype(np.uint8); n,lb,st,_=cv2.connectedComponentsWithStats(b,8); base=set(np.unique(lb[-max(4,H//30):]))-{0}
    if base and not solto: ok=cv2.dilate(np.isin(lb,list(base)).astype(np.uint8),np.ones((9,9),np.uint8)); m=m*np.maximum(ok,(m<.02))
    return firma(np.clip((m-.06)/.88,0,1),dd,lim)
def firma(m,d,lim):
    """Tira as manchas meio transparentes do recorte: decide pela profundidade se cada uma é frente ou céu, e fecha furos dentro da mata."""
    H,W=m.shape; r=max(3,int(W*7/1080))|1; s=((m>.14)&(m<.86)).astype(np.uint8); e=cv2.erode(s,np.ones((r,r),np.uint8))
    if e.any():
        b=cv2.dilate(e,np.ones((r+6,r+6),np.uint8))&s; n,lb,st,_=cv2.connectedComponentsWithStats(b,8)
        for i in range(1,n):
            x,y,w,h=st[i][:4]; c=lb[y:y+h,x:x+w]==i; m[y:y+h,x:x+w][c]=1. if float(d[y:y+h,x:x+w][c].mean())>lim*.8 else 0.
        k=cv2.dilate(b,np.ones((r,r),np.uint8))
        f=(m<.5).astype(np.uint8); n,lb,st,_=cv2.connectedComponentsWithStats(f,4)
        for i in range(1,n):
            x,y,w,h,a=st[i]
            if a<(W*.14)**2 and y>0 and k[y:y+h,x:x+w][lb[y:y+h,x:x+w]==i].any() and float(d[y:y+h,x:x+w][lb[y:y+h,x:x+w]==i].mean())>lim*.6: m[y:y+h,x:x+w][lb[y:y+h,x:x+w]==i]=1.
        v=cv2.GaussianBlur(m,(0,0),1.1); m=np.where(cv2.dilate(k,np.ones((5,5),np.uint8))>0,v,m)
    return m.astype(np.float32)
def camada(im,d,lim,faixa=.03):
    p=np.clip((d-lim)/faixa+.5,0,1).astype(np.float32)
    return np.clip((guiado(cinza(im),p,max(3,im.shape[1]//260),6e-4)-.08)/.84,0,1)
def horizonte(m):
    """Altura (px) da linha do horizonte: mediana, por coluna, de onde começa a frente contínua."""
    H,W=m.shape; f=(m>.5); base=np.array([H-np.argmin(f[::-1,x]) if not f[:,x].all() else 0 for x in range(0,W,max(1,W//200))]); topo=np.array([np.argmax(f[:,x]) for x in range(0,W,max(1,W//200))])
    return float(np.median(topo)),float(np.percentile(topo,80))
# ---------- enquadramento
def quadro(im,w,h,alvo=None,yh=None,fx=.5,fy=.5,z=1.0,estica=1.5):
    """Corta em w:h. Com 'alvo', põe o horizonte (yh, fração da foto) nessa altura e estica o céu quando falta."""
    H,W=im.shape[:2]; r=w/h
    if alvo is None or yh is None:
        cw,ch=(W,W/r) if W/H<r else (H*r,H); cw/=z; ch/=z
        x=min(max(fx*W-cw/2,0),W-cw); y=min(max(fy*H-ch/2,0),H-ch)
        return _corta(im,x,y,cw,ch,w,h)
    chao=(1-yh)*H; ch=chao/(1-alvo)/z; cw=ch*r
    if cw>W: cw=W; ch=cw/r
    cs=alvo*ch; tem=yh*H
    if cs>tem*estica: ch=tem*estica/alvo; cw=ch*r; cs=alvo*ch
    if ch>chao+cs: pass
    x=min(max(fx*W-cw/2,0),W-cw); hc=int(round(alvo*h)); hg=h-hc
    y1=yh*H+min(ch-cs,chao); baixo=_corta(im,x,yh*H,cw,y1-yh*H,w,hg)
    if cs<=tem: cima=_corta(im,x,yh*H-cs,cw,cs,w,hc)
    else:
        # céu esticado de baixo para cima: perto do horizonte quase nada, no alto mais
        n=np.arange(hc,dtype=np.float32)[::-1]/hc; k=cs/tem; a=1.0/k; m=n*(1-(1-a)*n**.8); m=m/m[0]*min(1,1) if m[0]>0 else m
        ys=(yh*H-m*tem).astype(np.float32); xs=(x+(np.arange(w,dtype=np.float32)+.5)*cw/w)
        esc=cw/w; src=im
        if esc>1.6: src=cv2.resize(im,None,fx=1/esc,fy=1/esc,interpolation=cv2.INTER_AREA); ys/=esc; xs/=esc
        cima=cv2.remap(src,np.repeat(xs[None],hc,0).astype(np.float32),np.repeat(ys[:,None],w,1).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    o=np.vstack([cima,baixo]); f=10
    o[hc-f:hc+f]=cv2.addWeighted(o[hc-f:hc+f],.5,cv2.GaussianBlur(o[hc-3*f:hc+3*f],(0,0),1.2)[2*f:4*f],.5,0)
    return o
def desce(im,k,espelho=False):
    """Prolonga o chão para baixo: a última faixa da foto vai se desfazendo em terra lisa, sem riscos. Com espelho, repete a textura (capim, palhada)."""
    H,W=im.shape[:2]; n=int(k*H)
    if espelho:
        f=im[-int(.26*H):]; o=[im]; t=0
        while t<n: f=f[::-1]; o.append(f); t+=f.shape[0]
        return np.vstack(o)[:H+n]
    l=im[-max(6,H//90):].astype(np.float32).mean(0,keepdims=True); S=[W/160,W/60,W/24,W/10,W/6]; L=[cv2.GaussianBlur(np.repeat(l,3,0),(0,0),s,borderType=cv2.BORDER_REPLICATE)[1] for s in S]
    t=np.clip(np.arange(n)/(n*.22),0,1)*(len(S)-1.001); i=t.astype(int); f=(t-i)[:,None,None]; L=np.stack(L); q=(L[i]*(1-f)+L[np.minimum(i+1,len(S)-1)]*f).astype(np.float32)
    r=np.random.default_rng(5); z=cv2.resize(r.normal(0,1,(max(8,n//14),max(8,W//34))).astype(np.float32),(W,n),interpolation=cv2.INTER_CUBIC)+.8*cv2.resize(r.normal(0,1,(max(8,n//5),max(8,W//9))).astype(np.float32),(W,n),interpolation=cv2.INTER_CUBIC)
    j=np.clip(np.arange(n)/(n*.10),0,1)[:,None,None].astype(np.float32); return np.vstack([im,np.clip(q*(1+.075*z[...,None]*j),0,255).astype(np.uint8)])
def _corta(im,x,y,cw,ch,w,h):
    H,W=im.shape[:2]; c=im[max(0,int(round(y))):min(H,max(int(round(y+ch)),int(round(y))+2)),max(0,int(round(x))):min(W,int(round(x+cw)))]
    return cv2.resize(c,(w,h),interpolation=cv2.INTER_AREA if c.shape[1]>w else cv2.INTER_LANCZOS4)
# ---------- acabamento
def luz(im,exp=0.,cont=1.05,sat=1.05,quente=.10,topo=0.,pe=.84,pe_ini=.52,pe_fim=.78,vin=.14,cor_pe=(30,56,12),cor_topo=(40,30,14)):
    x=im.astype(np.float32)/255; H,W=x.shape[:2]
    if exp: x=np.power(np.power(x,2.2)*(2.0**exp),1/2.2); x=x/(1+np.maximum(0,x-.9)*1.1)
    x=(x-.45)*cont+.45; g=x@np.array([.114,.587,.299],np.float32); x=g[...,None]+(x-g[...,None])*sat
    if quente: x=x*np.array([1-.16*quente,1-.01*quente,1+.10*quente],np.float32)
    yy=np.linspace(0,1,H,dtype=np.float32)[:,None]; xx=np.linspace(-1,1,W,dtype=np.float32)[None]
    if vin: x=x*(1-vin*np.clip((xx**2+((yy-.5)*2)**2)/2,0,1)**1.3)[...,None]
    if pe:
        t=np.clip((yy-pe_ini)/(pe_fim-pe_ini),0,1); t=t*t*(3-2*t)*pe; c=np.array(cor_pe,np.float32)/255
        x=x*(1-t[...,None])+(np.minimum(x,.75)*.14+c*.55)*t[...,None]
    if topo:
        t=np.clip(1-yy/.62,0,1); t=t*t*(3-2*t)*topo; c=np.array(cor_topo,np.float32)/255; x=x*(1-t[...,None])+(x*.42+c*.35)*t[...,None]
    return np.clip(x,0,1).astype(np.float32)
# ---------- letras
def _linha(t,px,ls,arq):
    f=ImageFont.truetype(str(MARCA/arq),px); x=0; pos=[]
    for i,c in enumerate(t):
        if i: x+=f.getlength(t[i-1]+c)-f.getlength(t[i-1])-f.getlength(c)+ls*px
        pos.append((x,c)); x+=f.getlength(c)
    return f,pos,x
def letreiro(linhas,w,larg,capmax,ls=-.03,arq="Montserrat-Bold.ttf",ent=.24,traco=0):
    """Devolve máscara (h,w) das letras, com cada linha ajustada à largura, e as faixas x de cada letra."""
    S=2; out=[]; fx=[]
    for t in linhas:
        f,p,x=_linha(t,200,ls,arq); px=200*larg*w*S/x; cap=px*(f.getbbox("H")[3]-f.getbbox("H")[1])/200
        if cap>capmax*S: px*=capmax*S/cap
        px=int(px); f,p,x=_linha(t,px,ls,arq); b=f.getbbox("H"); cap=b[3]-b[1]; asc=int(cap*.34) if any(c in "ÁÀÂÃÉÊÍÓÔÕÚÇ" for c in t) else int(cap*.06); des=int(cap*.26) if any(c in "Ç,Qjgpqy/" for c in t) else int(cap*.05)
        im=Image.new("L",(w*S,cap+asc+des),0); d=ImageDraw.Draw(im); x0=(w*S-x)/2-(f.getbbox(t[0])[0])/2
        for q,c in p: d.text((x0+q,asc-b[1]),c,font=f,fill=255,stroke_width=int(traco*px),stroke_fill=255)
        out.append((im,asc,cap,des)); fx.append([((x0+q)/S,(x0+q+f.getlength(c))/S) for q,c in p if c!=" "])
    lt=[c for c in linhas[-1] if c!=" "]; H=0; ys=[]; ant=0
    for i,(im,asc,cap,des) in enumerate(out):
        if i: H+=int(ent*min(cap,ant))-int(cap*.06)-out[i-1][3]
        ys.append(H); H+=im.height; ant=cap
    T=np.zeros((H,w*S),np.uint8)
    for y,(im,*_) in zip(ys,out): a=np.array(im); T[y:y+a.shape[0]]=np.maximum(T[y:y+a.shape[0]],a)
    m=cv2.resize(T,(w,H//S),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    return m,dict(cap=out[-1][2]/S,asc=out[0][1]/S,des=out[-1][3]/S,faixas=fx[-1],letras=lt,topo=ys[-1]/S+out[-1][1]/S)
def poe(m,H,y):
    T=np.zeros((H,m.shape[1]),np.float32); a=max(0,y); b=min(H,y+m.shape[0]); T[a:b]=m[a-y:b-y]; return T
def ocupa(m,inf,fr,y):
    h=m.shape[0]; H=fr.shape[0]; a=max(0,y); b=min(H,y+h)
    if b<=a: return 1,1
    mm=m[a-y:b-y]; ff=fr[a:b]; tot=mm.sum()+1e-6; g=0
    lin=mm[int(max(0,inf["topo"]-0)):]; lf=ff[int(max(0,inf["topo"])):]
    for x0,x1 in inf["faixas"]:
        c=lin[:,int(max(0,x0)):int(x1)+1]; s=c.sum()
        if s>0: g=max(g,float((c*lf[:,int(max(0,x0)):int(x1)+1]).sum()/s))
    ch=int(inf["cap"]*.20); y1=int(inf["topo"]+inf["cap"]); pe=mm[max(0,y1-ch):y1]; pf=ff[max(0,y1-ch):y1]
    if pe.shape[0]>ch//2:
        for (x0,x1),l in zip(inf["faixas"],inf["letras"]):
            if l in "ELZQJRÉÊ":   # o pé dessas letras precisa aparecer, senão viram outra
                c=pe[:,int(max(0,x0)):int(x1)+1]; s=c.sum()
                if s>0 and float((c*pf[:,int(max(0,x0)):int(x1)+1]).sum()/s)>.55: g=max(g,.60)
    cd=mm[y1+int(inf["cap"]*.03):]; cf=ff[y1+int(inf["cap"]*.03):]
    if cd.shape[0]>4:
        for (x0,x1),l in zip(inf["faixas"],inf["letras"]):
            if l=="Ç":   # sem a cedilha, POÇO vira POCO
                c=cd[:,int(max(0,x0)):int(x1)+1]; s=c.sum()
                if s>0 and float((c*cf[:,int(max(0,x0)):int(x1)+1]).sum()/s)>.30: g=max(g,.60)
    return float((mm*ff).sum()/tot),g
def compoe(x,M,fr,cor="branco",neb=.16,brilho=.5,desf=0,al=1.0):
    """Letras de pé na cena: cor puxada pela luz do lugar, brilho do sol por cima e a frente recortada."""
    H,W=M.shape; c=np.array(CORES.get(cor,cor),np.float32)[::-1]; loc=cv2.GaussianBlur(x,(0,0),W/16)
    ys=np.where(M.max(1)>.5)[0]; y0,y1=(ys[0],ys[-1]) if len(ys) else (0,H); t=np.clip((np.arange(H)-y0)/max(1,y1-y0),0,1)[:,None,None].astype(np.float32)
    k=c*(1-(.04+neb*t))+loc*(.04+neb*t)
    if cor!="verde":
        s=np.clip((x.mean(2)-.80)/.2,0,1); g=cv2.GaussianBlur(x*s[...,None],(0,0),W/22)*brilho; k=1-(1-np.clip(k,0,1))*(1-np.clip(g,0,1))
    if desf: M=cv2.GaussianBlur(M,(0,0),desf)
    a=(M*al)[...,None]; o=x*(1-a)+k*a
    if fr is not None:
        m=fr[...,None]; inv=1-fr; den=cv2.GaussianBlur(inv,(0,0),W/70)+1e-3; B=np.dstack([cv2.GaussianBlur(x[...,i]*inv,(0,0),W/70)/den for i in range(3)])
        F=np.clip((x-(1-m)*B)/np.maximum(m,.18),0,1); F=np.where(m>.97,x,F); o=x*(1-a)+(k*(1-m)+F*m)*a
    return np.clip(o,0,1)
def pinta(x,M,fr=None,cor="branco",al=.93):
    """Letras pintadas no chão: a textura da lavoura aparece por dentro da tinta."""
    H,W=M.shape; g=x.mean(2); b=cv2.GaussianBlur(g,(0,0),W/42)+.03; tx=np.clip(g/b,.35,1.7); sd=float(tx[M>.5].std()) if (M>.5).any() else 0; tx=1+(tx-1)*min(1,.12/max(sd,1e-3))
    c=np.array(CORES.get(cor,cor),np.float32)[::-1]; k=c*np.clip(.62+.38*tx**1.1,0,1.06)[...,None]
    a=M*al*np.clip(.66+.52*(tx-.35),.60,1); sm=np.roll(np.roll(M,3,0),3,1); bor=np.clip(M-sm,0,1)*.30; som=np.clip(sm-M,0,1)*.38
    if fr is not None: a=a*(1-fr); bor=bor*(1-fr); som=som*(1-fr)
    o=x*(1-som[...,None]); o=o*(1-a[...,None])+k*a[...,None]; return np.clip(o*(1-bor[...,None]*.5),0,1)
def deita(m,W,H,y0,y1,l0,l1,cx=.5):
    """Leva a máscara para o chão: linha de cima em y0 com largura l0, de baixo em y1 com largura l1 (frações)."""
    h,w=m.shape; xs=np.where(m.max(0)>.1)[0]; ys=np.where(m.max(1)>.1)[0]; m=m[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; h,w=m.shape
    s=np.float32([[0,0],[w,0],[w,h],[0,h]]); d=np.float32([[(cx-l0/2)*W,y0*H],[(cx+l0/2)*W,y0*H],[(cx+l1/2)*W,y1*H],[(cx-l1/2)*W,y1*H]])
    return cv2.warpPerspective(m,cv2.getPerspectiveTransform(s,d),(W,H),flags=cv2.INTER_AREA)

def objetos(d,lim=.10):
    """Vista de cima: o que se levanta do chão (máquina, árvore, silo), descontada a inclinação do terreno."""
    H,W=d.shape; s=cv2.resize(d,(160,int(160*H/W)),interpolation=cv2.INTER_AREA); h,w=s.shape; yy,xx=np.mgrid[0:h,0:w]; X=np.stack([xx.ravel()/w,yy.ravel()/h,np.ones(h*w)],1); v=s.ravel(); ok=np.ones_like(v,bool)
    for _ in range(6): c,*_r=np.linalg.lstsq(X[ok],v[ok],rcond=None); r=v-X@c; ok=r<np.percentile(r,75)
    YY,XX=np.mgrid[0:H,0:W].astype(np.float32); return d-(c[0]*XX/W+c[1]*YY/H+c[2]).astype(np.float32)-lim

def escurece(x,T,alvo=.50,minimo=.62):
    """Filtro graduado atrás das letras claras, como o de lente: baixa a luz só na altura delas, sem marcar o céu."""
    g=x.mean(2); L=float((g*T).sum()/(T.sum()+1e-6))
    if L<=alvo: return x
    k=1-max(minimo,alvo/L); H=x.shape[0]; ln=T.max(1); ln=cv2.GaussianBlur(cv2.dilate(ln[:,None],np.ones((int(H*.10)|1,1))),(1,0x1|int(H*.5)|1),H*.10); ln=(ln/ln.max()).reshape(H,1,1)
    y=x*(1-k*ln); return np.clip(y+(y-y.mean(2,keepdims=True))*.10*ln,0,1)
