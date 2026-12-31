# Composição da cena de Ano Novo: lavoura + céu + números de folhagem + sol, raios, névoa e sombra
import numpy as np, cv2, sys, json
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
fmt=sys.argv[1]; esc=float(sys.argv[2]) if len(sys.argv)>2 else 1.0   # 1.0 = 2160 px de largura
W=int(2160*esc); H=int({"feed":2700,"story":3840,"google":1620}[fmt]*esc)
HY=int({"feed":1350,"story":1830,"google":978}[fmt]*esc)           # horizonte
XZ=0.3765                                                 # x do centro do zero (fração)
if fmt=="google": W,H,HY,XZ,esc=2160,1620,846,.15+.70*.3765,.70   # cena em 70%, centralizada: no celular o Google corta em 16:9 e tudo tem de caber entre y=128 e y=772 (em 900)
def ler(p): return np.asarray(Image.open(p).convert("RGB")).astype(np.float32)/255
def rs(a,w,h): 
    return cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if a.shape[1]>w else cv2.INTER_CUBIC)
def lin(a): return np.power(np.clip(a,0,None),2.2)
def srgb(a): return np.power(np.clip(a,0,1),1/2.2)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def blur(a,s): return cv2.GaussianBlur(a,(0,0),s)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
# ---------------- lavoura
g=ler("alta/33786601.jpg"); hy=2114; vx=4406
alt=g.shape[0]-hy; k=max((H-HY)/alt,.40*esc); larg=W/k; x0=vx-XZ*larg
topo=int(170)                                            # faixa com a linha de árvores
rec=g[hy-topo:, int(x0):int(x0+larg)]
hr=int(round((alt+topo)*k)); rec=rs(rec,W,hr); yt=HY-int(round(topo*k))
G=np.zeros((H,W,3),np.float32); n=min(H-yt,hr); G[yt:yt+n]=rec[:n]
if yt+n<H: G[yt+n:]=G[yt+n-1]
# árvores do horizonte: chave de luminância
L=G@np.array([.2126,.7152,.0722],np.float32)
arv=(1-ss(.30,.50,L))*ss(yt,yt+20*esc,yy)
maskG=np.where(yy>=HY,1.0,np.where(yy>=yt,arv,0)).astype(np.float32); maskG=blur(maskG,1.0*esc)
# clarear a lavoura e aquecer (contraluz da manhã)
gl=lin(G); 
prof=np.clip((yy-HY)/(H-HY),0,1)
gl*= (2.75-0.35*prof)[...,None]
gl=gl/(1+gl*.42)*1.20; gl=gl+np.array([.011,.018,.005],np.float32)
verde=np.array([1.04,1.06,.80],np.float32); gl*=verde
# ---------------- céu
s=ler("alta/29252410.jpg")[:,::-1].copy(); syh=3478; sx=s.shape[1]-2905; s=cv2.bilateralFilter(s,11,.06,9); s=cv2.GaussianBlur(s,(0,0),2.2)
hs=HY; W2=min(4470,int(hs and (syh)*W/hs)); 
larg_s=min(4100 if fmt=='story' else 3950, syh*W/HY); x0s=sx-XZ*larg_s; x0s=max(0,min(x0s,s.shape[1]-larg_s)); y0s=syh-larg_s*HY/W
C=rs(s[int(max(0,y0s)):syh,int(x0s):int(x0s+larg_s)],W,HY)
sl=lin(C)
# de crepúsculo para manhã clara: levanta a exposição e comprime
ey=1-np.clip(yy[:HY]/HY,0,1)
sl=sl*(2.55+1.15*ey)[...,None]; sl=sl/(1+sl*.60)*1.30
lum=sl@np.array([.2126,.7152,.0722],np.float32); sl=lum[...,None]+(sl-lum[...,None])*1.0
S=np.zeros((H,W,3),np.float32); S[:HY]=sl; S[HY:]=sl[-1:]
base=S*(1-maskG[...,None])+gl*maskG[...,None]
# ---------------- névoa quente no horizonte
sxp=XZ*W; syp=HY-118*esc
dx=(xx-sxp)/W; 
nev=np.exp(-((yy-HY)/(np.where(yy<HY,150,78)*esc))**2)
warm=np.array([1.0,.80,.50],np.float32)
nv=(nev*(.30+.55*np.exp(-(dx/.30)**2)))[...,None]
base=base*(1-nv*.72)+warm*nv*.95
np.save(f"tmp_base_{fmt}.npy",base.astype(np.float16)) if False else None
# ---------------- números
N=np.asarray(Image.open("num2027b.png").convert("RGBA")).astype(np.float32)/255
nh,nw=N.shape[:2]; nhy=880/1200*nh
WN=int(2160*esc); XN=(W-WN)//2; N=rs(N,WN,int(nh*WN/nw)); nhy=880*esc
oy=int(round(HY-nhy)); 
A=np.zeros((H,W),np.float32); NC=np.zeros((H,W,3),np.float32)
A[oy:oy+N.shape[0],XN:XN+WN]=N[...,3]; NC[oy:oy+N.shape[0],XN:XN+WN]=N[...,:3]
nl=lin(NC)
# plantas da lavoura na frente da base dos números (borda irregular)
yb=HY+152*esc
rng=np.random.default_rng(5); r=rng.normal(size=W); r=np.convolve(r,np.ones(int(5*esc)|1)/(int(5*esc)|1),'same'); r=(r-r.min())/(r.max()-r.min())
r2=np.convolve(rng.normal(size=W),np.ones(int(41*esc)|1)/(int(41*esc)|1),'same'); r2=(r2-r2.min())/(r2.max()-r2.min())
alt_p=(10+34*r+16*r2)*esc
frente=ss(0,5*esc,yy-(yb-alt_p[None,:]))
A2=A*(1-frente)
# ---------------- sombra projetada (na direção da câmera)
sh=np.zeros((H,W),np.float32)
am=blur(A,3*esc)
base_y=int(yb)
sil=am[int(HY-660*esc):base_y][::-1]                   # silhueta invertida
comp=H-base_y
esticar=2.6
alvo=cv2.resize(sil,(W,int(sil.shape[0]*esticar)),interpolation=cv2.INTER_LINEAR)[:comp]
# abre em leque a partir do ponto de fuga
for j in range(0,comp):
    pass
yj=np.arange(comp,dtype=np.float32); f=(HY+152*esc-HY+yj)/(152*esc)   # escala de perspectiva
mapx=((xx[:comp]-sxp)/(1+ (f[:,None]-1)*.42)+sxp).astype(np.float32); 
ysrc=(sil.shape[0]*(1-1/(1+(f-1)*.75)))                        # quanto mais perto, mais alto na silhueta
mapy=np.repeat(ysrc[:,None],W,1).astype(np.float32)
so=cv2.remap(sil,mapx,mapy,cv2.INTER_LINEAR,borderValue=0)
# desfoque crescente
b1,b2,b3=blur(so,5*esc),blur(so,16*esc),blur(so,42*esc); t=np.clip(yj/comp,0,1)[:,None]
so=np.where(t<.25,b1*(1-t/.25)+b2*(t/.25),b2*(1-(t-.25)/.75)+b3*((t-.25)/.75))
sh[base_y:]=so*(1-.62*np.clip(yj/comp,0,1)[:,None])
sombra=np.array([.52,.58,.56],np.float32)
base=base*(1-sh[...,None]*(1-sombra))
# contato
ct=blur(A,16*esc)*np.exp(-((yy-yb)/(34*esc))**2); base*=1-.42*ct[...,None]
# ---------------- sol
R=np.sqrt((xx-sxp)**2+(yy-syp)**2)/esc
disco=1-ss(44,58,R); halo=np.exp(-(R/150)**1.25); largo=np.exp(-(R/560)**1.15)
sol=(disco*2.4)[...,None]*np.array([1,.97,.86],np.float32)+(halo*.95)[...,None]*np.array([1,.86,.52],np.float32)+(largo*.40)[...,None]*np.array([1,.76,.42],np.float32)
ceu=(1-maskG)
base=base+sol*np.where(yy<HY,1,np.exp(-(yy-HY)/(60*esc)))[...,None]*(.25+.75*ceu)[...,None]
# compõe números; luz do sol "vaza" um pouco nas bordas
nl=nl*1.38
vaz=np.exp(-(R/300)**1.3)[...,None]*np.array([1,.80,.40],np.float32)
nl=nl*(1+1.5*vaz)+.10*vaz
im=base*(1-A2[...,None])+nl*A2[...,None]
ond=blur(cv2.resize(rng.normal(size=(12,40)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC),30*esc); ond=ond/np.abs(ond).max()
nb=np.exp(-((yy-(yb-14*esc)-16*esc*ond)/(np.where(yy<yb-14*esc,46,60)*esc))**2)*(.20+.26*np.exp(-((xx-sxp)/W/.30)**2))*(1+.35*ond); nb=np.clip(nb,0,1)
im=im*(1-nb[...,None]*.80)+np.array([.98,.80,.50],np.float32)*nb[...,None]*.80
# ---------------- raios (borrão radial da claridade do céu, tapada pelos números)
esc_r=.25
fonte=(np.exp(-(R/430)**1.4)*np.where(yy<HY+10*esc,1,0)*(1-A))
f_=cv2.resize(fonte,None,fx=esc_r,fy=esc_r,interpolation=cv2.INTER_AREA); hh,ww=f_.shape
cx,cy=sxp*esc_r,syp*esc_r; ac=np.zeros_like(f_); yy2,xx2=np.mgrid[0:hh,0:ww].astype(np.float32); K=70
for i in range(K):
    q=1-.0125*i; m=cv2.remap(f_,(cx+(xx2-cx)*q).astype(np.float32),(cy+(yy2-cy)*q).astype(np.float32),cv2.INTER_LINEAR); ac+=m*(.975**i)
ac/=ac.max(); raios=cv2.resize(ac,(W,H),interpolation=cv2.INTER_CUBIC)
im=im+ (np.clip(raios,0,1)**1.15*.55)[...,None]*np.array([1,.80,.46],np.float32)*(1-.55*A2)[...,None]
# bloom geral
bl=blur(np.clip(im-0.82,0,3),46*esc); im=im+bl*.42
# ---------------- acabamento
im=im/(1+np.maximum(im-.72,0)*.55)
o=srgb(im); lum=(o@np.array([.2126,.7152,.0722],np.float32))[...,None]; o=lum+(o-lum)*1.10
o=np.clip(o,0,1); o=o+ .05*(o-.5)*(1-np.abs(2*o-1))
# apoio suave atrás do texto
yt_={"feed":1920,"story":2450,"google":1690}[fmt]*esc; ap=np.exp(-((yy-yt_)/(150*esc))**2-((xx-W/2)/(W*.44))**4)[...,None]; o=o*(1-.24*ap)
# leve escurecida no pé, para o texto e a logo
pe=ss(H*{"feed":.60,"story":.56,"google":.62}[fmt],H,yy)[...,None]; o=o*(1-.26*pe)
gr=rng.normal(size=(H,W,1)).astype(np.float32)*.0045; o=np.clip(o+gr,0,1)
Image.fromarray((o*255+.5).astype(np.uint8)).save(f"cena_{fmt}.png")
print("ok",o.shape)
