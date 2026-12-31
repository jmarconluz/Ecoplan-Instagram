# Pivô ao pôr do sol: limpa a placa de marca, faz o recorte da estrutura e separa fundo e frente
import numpy as np, cv2, sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
a=np.asarray(Image.open("alta/26903736.jpg").convert("RGB")).copy()
# 1) placa: apaga só as letras claras, dentro da placa
px,py,qx,qy=2976,1744,3262,1838
r=a[py:qy,px:qx].astype(np.float32); lum=r@np.array([.2126,.7152,.0722],np.float32)
sat=(r.max(2)-r.min(2))/(r.max(2)+1)
poli=np.array([[2980,1738],[3262,1758],[3262,1812],[3232,1846],[3000,1828],[2980,1800]],np.int32)-[px,py]
dentro=np.zeros(lum.shape,np.uint8); cv2.fillPoly(dentro,[poli],1)
let=(dentro>0).astype(np.uint8); let=cv2.dilate(let,np.ones((3,3),np.uint8))
corp=np.array([24.,30.,34.]); print("cor da placa",corp, let.mean())
rng=np.random.default_rng(1); novo=corp+rng.normal(0,5,size=r.shape[:2])[...,None]
m=cv2.GaussianBlur(let.astype(np.float32),(0,0),2)[...,None]*(cv2.GaussianBlur(dentro.astype(np.float32),(0,0),1.5)[...,None])
a[py:qy,px:qx]=np.clip(r*(1-m)+novo*m,0,255).astype(np.uint8)
# 2) enquadramento 4:5 (2160 de largura) com a foto deslocada para cima
X0=2160; LG=3200; W,H=2160,2700; k=W/LG; desloc=220
c=cv2.resize(a[:,X0:X0+LG],(W,int(4000*k)),interpolation=cv2.INTER_AREA).astype(np.float32)/255
im=np.zeros((H,W,3),np.float32); n=c.shape[0]-desloc; im[:n]=c[desloc:desloc+n]
# pé: continua a lavoura espelhada e escurece
falta=H-n; ext=c[c.shape[0]-falta-260:c.shape[0]-20][:,::-1]            # trecho de baixo da própria lavoura, espelhado na horizontal
mist=240; ini=n-mist; tam=H-ini; ext=cv2.resize(ext,(W,tam),interpolation=cv2.INTER_CUBIC)
mx=np.ones((tam,1,1),np.float32); mx[:mist,0,0]=np.linspace(0,1,mist)**1.2
im[ini:]=np.where(np.arange(tam)[:,None,None]<mist, im[ini:]*(1-mx)+ext*mx, ext)
yy=np.arange(H,dtype=np.float32)[:,None]
def ss(a_,b_,x): t=np.clip((x-a_)/(b_-a_),0,1); return t*t*(3-2*t)
# 3) recorte da estrutura contra o céu
L=im@np.array([.2126,.7152,.0722],np.float32)
HOR=1722                                         # horizonte (2x)
kernel=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61))
fundo=cv2.morphologyEx(L,cv2.MORPH_CLOSE,kernel); fundo=cv2.GaussianBlur(fundo,(0,0),10)
raz=L/np.maximum(fundo,1e-3)
est=(1-ss(.62,.86,raz))*(1-ss(.36,.50,L))
k2=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)); f2=cv2.GaussianBlur(cv2.morphologyEx(L,cv2.MORPH_CLOSE,k2),(0,0),2); r2=L/np.maximum(f2,1e-3)
fino=1-ss(.80,.93,r2); est=np.maximum(est,fino)
# partes largas (caixa, placa, pneus): escuro absoluto na região da torre
esc=(1-ss(.20,.34,L)); caixa=np.zeros_like(L); caixa[int(1722*.42):HOR,0:1200]=1
largo=esc*caixa; est=np.maximum(est,largo)
est*=ss(200,330,np.repeat(yy,W,1))
# tira pontinhos de nuvem: só ficam componentes ligados à estrutura (ou fios compridos)
bw=(est>.25).astype(np.uint8); nc,lb,stt,_=cv2.connectedComponentsWithStats(bw,connectivity=8)   # componentes soltos
ok=np.zeros(nc,bool)
for q in range(1,nc):
    x,y,ww,hh,ar=stt[q]
    if ar>2500 or max(ww,hh)>150: ok[q]=True
est=est*cv2.dilate(ok[lb].astype(np.uint8),np.ones((5,5),np.uint8))
chao=ss(HOR-10,HOR+14,np.repeat(yy,W,1))
al=np.maximum(est,chao)
Image.fromarray((al*255).astype(np.uint8)).save("pivo_mask.png")
np.save("pivo_im.npy",im.astype(np.float16)); np.save("pivo_al.npy",al.astype(np.float16))
# 4) luz: abre a exposição e limpa o tom do céu
def lin(x): return np.power(np.clip(x,0,None),2.2)
g=lin(im); topo=1-np.clip(yy/HOR,0,1)
g=g*(1.42+.10*topo[...,None]); g=g*np.array([.99,1.0,1.03],np.float32)
g=g/(1+g*.16)
pe=ss(HOR+40,H-260,np.repeat(yy,W,1))[...,None]; g=g*(1-.74*pe)
o=np.power(np.clip(g,0,1),1/2.2); lm=(o@np.array([.2126,.7152,.0722],np.float32))[...,None]; o=np.clip(lm+(o-lm)*1.10,0,1)
Image.fromarray((o*255+.5).astype(np.uint8)).save("arte/ana_fundo.jpg",quality=92)
fr=np.dstack([o,al]); Image.fromarray((fr*255+.5).astype(np.uint8),"RGBA").save("arte/ana_frente.png")
v=np.hstack([cv2.resize(im,(720,900),interpolation=cv2.INTER_AREA),np.repeat(cv2.resize(al,(720,900),interpolation=cv2.INTER_AREA)[...,None],3,2)])
Image.fromarray((np.clip(v,0,1)*255).astype(np.uint8)).save("pv.jpg",quality=90)
