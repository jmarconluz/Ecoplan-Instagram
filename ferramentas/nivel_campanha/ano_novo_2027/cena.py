"""Ano Novo 2027, versao 2: produtor de camisa branca diante da soja em linhas, sol nascendo no fim das linhas.
uso: cena2.py feed|story|google [S]   Fotos: Unsplash 1779043152010 (soja em linhas) e 1562702076 (folhas); Pexels 13463293 (produtor), 39146044 (chapeu), 13463274 e 13463300 (ceu)"""
import sys,cv2,numpy as np
from PIL import Image,ImageFont,ImageDraw
Image.MAX_IMAGE_PIXELS=None
fmt=sys.argv[1]; S=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
G={"feed":dict(W=1080,H=1350,hor=672,soja=1345,sol=(752,650),hp=1330,hx=268,num=(70,1030,178,690),fol=(1165,1290,1620,-190)),
   "story":dict(W=1080,H=1920,hor=968,soja=1420,sol=(756,944),hp=1440,hx=282,num=(60,1030,392,986),fol=(1560,1700,2050,-330)),
   "google":dict(W=1200,H=900,hor=392,soja=1690,sol=(948,372),hp=1190,hx=262,num=(440,1160,134,430),fol=(770,860,1500,-160))}[fmt]
W,H=int(G["W"]*S),int(G["H"]*S); rng=np.random.default_rng(27); hor=G["hor"]; sx,sy=G["sol"]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X,Y=xx/S,yy/S; LU=np.array([.299,.587,.114],np.float32); r=np.hypot(X-sx,Y-sy)
def blur(a,s): return cv2.GaussianBlur(a,(0,0),max(s*S,.3))
def rs(a,w,h): return cv2.resize(a,(int(round(w)),int(round(h))),interpolation=cv2.INTER_AREA if a.shape[1]>w else cv2.INTER_CUBIC).clip(0,1)
def smooth(a,lo,hi): t=((a-lo)/(hi-lo)).clip(0,1); return t*t*(3-2*t)
def screen(a,b): return 1-(1-a)*(1-np.clip(b,0,1))
def c(h): h=h.lstrip("#"); return np.array([int(h[i:i+2],16) for i in (0,2,4)],np.float32)/255
def rd(p): return cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB).astype(np.float32)/255
def mix(a,b,m): return a*(1-m)+b*m
def cola(a,x,y,val=0):    # a em pixels, canto (x,y) em CSS
    o=np.full((H,W)+a.shape[2:],val,np.float32); x0,y0=int(round(x*S)),int(round(y*S)); sx0,sy0=max(0,-x0),max(0,-y0); dx,dy=max(0,x0),max(0,y0); w=min(W-dx,a.shape[1]-sx0); h=min(H-dy,a.shape[0]-sy0)
    if w>0 and h>0: o[dy:dy+h,dx:dx+w]=a[sy0:sy0+h,sx0:sx0+w]
    return o
# ================= CEU
def poe(cg,x0,y1,esc):    # x0: borda esquerda (css); y1: base da foto (css)
    cg=rs(cg,cg.shape[1]*esc,cg.shape[0]*esc); ox,oy=x0*S,y1*S-cg.shape[0]; w,h=cg.shape[1]-1,cg.shape[0]-1
    Mx=np.abs(xx-ox); Mx=np.where(Mx>w,2*w-Mx,Mx); My=np.abs(yy-oy).clip(0,h); return cv2.remap(cg,Mx.astype(np.float32),My.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def limpa(im,cx):
    for x,y,w,h in cx:
        x0,y0,x1,y1=max(0,int(x-w)),max(0,int(y-h)),min(im.shape[1],int(x+w)),min(im.shape[0],int(y+h)); m=np.zeros((y1-y0,x1-x0),np.uint8); m[int(y-h*.62)-y0:int(y+h*.62)-y0,max(0,int(x-w*.62)-x0):int(x+w*.62)-x0]=255
        im[y0:y1,x0:x1]=cv2.inpaint((im[y0:y1,x0:x1]*255).astype(np.uint8),m,9,cv2.INPAINT_TELEA).astype(np.float32)/255
    return im
ca=limpa(rd("alta/13463274.jpg"),[(1858,1428,84,130),(735,1845,95,65),(1165,2090,45,40),(1460,2050,45,32),(780,415,40,40)])[:2130]
ea=max(W/ca.shape[1],(hor*S*.86)/ca.shape[0])*1.02; KA=poe(ca,(W-ca.shape[1]*ea)/S,hor,ea); md=cv2.medianBlur((KA*255).astype(np.uint8),2*int(9*S)+1).astype(np.float32)/255; KA=np.maximum(KA,md-.055)
cb=limpa(rd("alta/13463300.jpg"),[(2955,2392,95,80)])[:2765][:,::-1]; eb=W/cb.shape[1]*(1.14 if fmt=="google" else 1.05); KB=poe(cb,sx-.70*cb.shape[1]*eb/S,hor+8,eb); md=cv2.medianBlur((KB*255).astype(np.uint8),2*int(13*S)+1).astype(np.float32)/255; wz=smooth(-Y,-(hor-95),-(hor-125))[...,None]; KB=mix(KB,np.minimum(KB,md+.035),wz)
def grada(K,p,det):
    L=K@LU; t=smooth(Y,hor-min(700,hor+15),hor+6)[...,None]; top,mid,low=c("#0a66ad"),c("#93d0e4"),c("#ffc468"); g=np.where(t<.52,mix(top,mid,t/.52),mix(mid,low,(t-.52)/.48)); d=(L-blur(L,60))[...,None]
    return (K**.82*1.06)*p+(g*(.80+.42*smooth(L,.15,.85))[...,None]+d*np.array([1.35,1.15,.95],np.float32)*det)*(1-p)
mb=smooth(Y,hor-270,hor-120)[...,None]; K=mix(grada(KA,.40,1.9),grada(KB,.42,1.6),mb).clip(0,1)
qh=np.exp(-(np.hypot((X-sx)/560,(Y-hor+6)/170))**2)[...,None]; K=mix(K,K*c("#ffa548"),.58*qh)+c("#ff8424")*.14*qh        # laranja do nascer do sol
an=np.arctan2(Y-sy,X-sx); na=720; b=rng.random(na).astype(np.float32); b=cv2.GaussianBlur(np.r_[b,b,b][None],(0,0),5.5)[0][na:2*na]; b=((b-b.min())/(b.max()-b.min()))**1.8
raio=np.interp(((an+np.pi)/(2*np.pi)*na).ravel(),np.arange(na),b).reshape(H,W).astype(np.float32); ceu_r=raio*np.exp(-r/520)*smooth(r,24,170)
K=screen(K,(blur(ceu_r,3)*.34)[...,None]*c("#ffdf9c"))
sol=np.exp(-(r/30)**2)[...,None]*c("#fffef6")*1.2+np.exp(-r/62)[...,None]*c("#fff2c8")*.85+np.exp(-r/140)[...,None]*c("#ffd070")*.62+np.exp(-r/380)[...,None]*c("#ff9f38")*.46
K=screen(K.clip(0,1),sol); Ks=K.copy()
# ================= NUMERO
def numero():
    x0,x1,y0,y1=[v*S for v in G["num"]]; f=ImageFont.truetype("fontes/NotoSerifDisplay.ttf",1400); f.set_variation_by_axes([520,66]); g=[]
    for ch in "2027":
        bb=f.getbbox(ch); m=Image.new("L",(bb[2]-bb[0]+20,bb[3]-bb[1]+20),0); ImageDraw.Draw(m).text((10-bb[0],10-bb[1]),ch,font=f,fill=255); g.append(np.asarray(m.crop(m.getbbox()),np.float32)/255)
    gap=70; tot=sum(a.shape[1] for a in g)+gap*3; alt=max(a.shape[0] for a in g); o=np.zeros((alt,tot),np.float32); x=0
    for a in g: o[(alt-a.shape[0])//2:(alt-a.shape[0])//2+a.shape[0],x:x+a.shape[1]]=a; x+=a.shape[1]+gap
    o=cv2.resize(o,(int(x1-x0),int(y1-y0)),interpolation=cv2.INTER_AREA); N=np.zeros((H,W),np.float32); N[int(y0):int(y0)+o.shape[0],int(x0):int(x0)+o.shape[1]]=o; return N
N=numero(); nt=smooth(Y,G["num"][2],G["num"][3]); cn=mix(c("#053f2c"),c("#1f9a57"),smooth(nt,.05,.75)[...,None])*(1+.5*np.exp(-r/360)[...,None])
nuv=smooth((Ks@LU)-blur(Ks@LU,40),.02,.22); a_=N*(1-smooth(nt,.46,.97))*(1-.5*np.exp(-(r/170)**2))*(1-.30*nuv)
Nb=blur(N,1.2); lz=np.clip(Nb-np.roll(np.roll(Nb,int(-3*S),1),int(-3*S),0),0,1)*N; sb=np.clip(blur(np.roll(np.roll(N,int(6*S),0),int(-5*S),1),9)-N,0,1)*.22*(1-nt)
K=K*(1-sb[...,None]); K=mix(K,cn,a_[...,None]); K=screen(K,(lz*.95*(1-smooth(nt,.42,.92)))[...,None]*c("#ffe3a3"))
# ================= LAVOURA DE SOJA
so=rd("alta/u1779043152010-3591365838aa.jpg"); ws=G["soja"]; hs=ws*so.shape[0]/so.shape[1]; so=so[int(.485*so.shape[0]):]; topo=hor-.5045*hs; so=rs(so,ws*S,ws*S*so.shape[0]/so.shape[1]); F=cola(so,min(0,sx-.5635*ws),topo+.485*hs); L=F@LU
prof=smooth(Y,hor,hor+330)                                       # 0 = longe, 1 = perto
hi=smooth(L,.22,.62); g=mix(F,L[...,None],.10); g=(g**1.10)*mix(np.array([1.12,.86,.56],np.float32),np.array([.82,.92,.58],np.float32),prof[...,None])*(1.02-.34*prof[...,None])
ql=np.exp(-(np.hypot((X-sx)/470,(Y-hor)/330))**1.5); g=g*(1+ql[...,None]*np.array([1.05,.42,.06],np.float32)*(.25+.90*hi[...,None])); g=mix(g,g*np.array([1.20,.88,.56],np.float32),(.60*hi*(1-.55*prof))[...,None])
g=screen(g.clip(0,1),(ql**1.4*.38)[...,None]*c("#ff9226"))
ms=1-smooth(Y,hor-3,hor+3); cz=smooth(F[...,2]-F[...,0],-.02,.06)*(Y<hor+14)*(1-smooth(Y,hor+2,hor+12)); ms=np.maximum(ms,cz)     # ceu da foto original sai
img=mix(g,K,ms[...,None])
nv=np.exp(-((Y-hor-2)/26)**2)*(.35+.55*np.exp(-(np.abs(X-sx)/300)**2))*.72; img=mix(img,np.broadcast_to(c("#ffc676"),img.shape),nv[...,None])
nv=np.exp(-((Y-hor-34)/70)**2)*np.exp(-(np.abs(X-sx)/420)**2)*.30; img=screen(img,nv[...,None]*c("#ffa241"))
# ================= PRODUTOR
hr=rd("homem_cor.webp"); ha,hh=[cv2.imread(f"homem_{n}.webp",0).astype(np.float32)/255 for n in ("alfa","chapeu")]; ph=G["hp"]; k=ph*S/hr.shape[0]; pw=ph*hr.shape[1]/hr.shape[0]
pre=np.dstack([rs(np.dstack([hr*ha[...,None],ha]),hr.shape[1]*k,ph*S),rs(ha*hh,hr.shape[1]*k,ph*S)]); x0,y0=G["hx"]-1402/3733*pw,hor-.585*ph; P=cola(pre,x0,y0); A=P[...,3]; hat=P[...,4]; M=P[...,:3]/np.maximum(A,.003)[...,None]
yf=y0+ph
if yf<G["H"]: A=A*(1-smooth(Y,yf-40,yf-4))
fh=(Y-y0)/ph; Lm=(M@LU)[...,None]
M=(M**1.12)*mix(np.array([.70,.72,.80],np.float32),np.array([.95,.86,.72],np.float32),smooth(X,G["hx"]-190,G["hx"]+230)[...,None])     # contraluz: sombra fria de um lado, quente do outro
M=M*(1-.10*smooth(fh,.60,.82))[...,None]
M=M+Lm*np.array([.09,.10,.03],np.float32)*smooth(fh,.55,.80)[...,None]*.55      # verde da lavoura devolvido na barra da camisa
bA=blur(A,1.0); lado=np.clip(bA-np.roll(bA,int(-7*S),1),0,1); cima=np.clip(bA-np.roll(bA,int(6*S),0),0,1); lar=np.clip(blur(A,3)-np.roll(blur(A,3),int(-22*S),1),0,1)
dist=np.exp(-(np.hypot(X-sx,(Y-hor)*1.1)/560)**2); vis=1-smooth(Y,hor+190,hor+420)
rim=A*(blur(lado,.9)*.95+blur(cima,.9)*.50)*(.30+1.0*dist)*vis; M=screen(M.clip(0,1),(rim*1.25).clip(0,1)[...,None]*c("#ffcf78")); M=screen(M,(A*lar*.46*(.25+dist)*vis)[...,None]*c("#ffae45"))
esq=np.clip(bA-np.roll(bA,int(5*S),1),0,1); M=screen(M,(A*blur(esq,1)*.13*vis)[...,None]*c("#bfe0f5"))
M=screen(M,blur(img*(1-A[...,None]),12)*A[...,None]*.15*vis[...,None])
som=blur(np.roll(A,int(10*S),1)*smooth(Y,hor+250,hor+420),16)*(1-A)*.35; img=img*(1-som[...,None]); img=mix(img,M,A[...,None])
# ================= LUZ NA FRENTE DE TUDO
img=screen(img,(blur(raio*np.exp(-r/360)*smooth(r,24,170),3)*.16)[...,None]*c("#ffd892")); img=screen(img,(np.exp(-r/210)*.20)[...,None]*c("#ffc062"))
est=np.zeros((H,W),np.float32)
for i in range(12):
    t=i*np.pi/6+.13; d=np.abs(-(X-sx)*np.sin(t)+(Y-sy)*np.cos(t)); l=(X-sx)*np.cos(t)+(Y-sy)*np.sin(t); comp=170 if i%2 else 100; est+=np.where(l>0,np.exp(-(d/(1.1+l*.012))**2)*np.exp(-l/(comp*.42)),0)
img=screen(img,(blur(est,.8)*.42*(1-.8*A))[...,None]*c("#fff1cf"))
# ================= BASE PARA O TEXTO
bs=(smooth(Y,hor+70,hor+470)*.50+.16*smooth(X,470,640)*smooth(Y,hor+40,hor+150)*(1-smooth(Y,hor+560,hor+700)))*(1-.35*A); img=mix(img,img*np.array([.30,.42,.30],np.float32)+c("#03140a")*.55,bs[...,None].clip(0,.9))
# ================= FOLHAS DE SOJA DESFOCADAS PERTO DA CAMERA
fo=rd("alta/u1562702076-c719c8796b8d.jpg")[640:]; y1,y2,wf,xf=G["fol"]; fo=rs(fo,wf*S,wf*S*fo.shape[0]/fo.shape[1]); Q=cola(fo,xf,y1-60); Lq=blur(Q@LU,2); linha=y1+(y2-y1)*smooth(X,G["W"]*.30,G["W"]*.62)
aq=smooth((Y-linha)/90+(Lq-.22)*2.1,-.10,.75)*(Y>y1-58); aq=blur(aq,5); Q=blur(Q,7); lq=(Q@LU)[...,None]; Q=(lq+(Q-lq)*1.25)*np.array([.92,.98,.42],np.float32)*(.86-.42*smooth(Y,y1,G["H"]))[...,None]; Q=screen(Q.clip(0,1),(smooth(lq[...,0],.36,.66)*.24*(1-smooth(Y,y1+40,G["H"]-60)))[...,None]*c("#ffb84a"))
img=mix(img,Q,(aq*.97)[...,None])
# ================= ACABAMENTO
Pt=np.zeros((H,W),np.float32)
for _ in range(70):
    px,py=rng.normal(sx-10,230),hor+abs(rng.normal(0,95))-30; R=rng.uniform(1.0,3.2) if rng.random()<.86 else rng.uniform(5,10)
    if 0<px<G["W"] and 0<py<G["H"]: cv2.circle(Pt,(int(px*S),int(py*S)),max(1,int(R*S)),float(rng.uniform(.25,.8)*(1 if R<4 else .26)),-1,cv2.LINE_AA)
img=screen(img,(blur(Pt,1.3)*(1-A)*.70)[...,None]*c("#ffe4a6"))
br=np.clip(img-.72,0,1); img=screen(img,blur(br,22)*.55)          # brilho difuso das altas luzes
det=img-blur(img,2.2); img=img+det*(.36-.24*A)[...,None]                              # nitidez
l=(img@LU)[...,None]; img=l+(img-l)*1.03; img=mix(img,img*img*(3-2*img),.22)   # cor e contraste
vg=1-.26*smooth(np.hypot((X-G["W"]/2)/G["W"],(Y-G["H"]*.46)/G["H"]),.42,.80); img=img*vg[...,None]; img=img+rng.normal(0,.007,(H,W,1)).astype(np.float32); img=img.clip(0,1)
cv2.imwrite(f"arte/cena_{fmt}.png",cv2.cvtColor((img*255+.5).astype(np.uint8),cv2.COLOR_RGB2BGR)); print(fmt,img.shape)
