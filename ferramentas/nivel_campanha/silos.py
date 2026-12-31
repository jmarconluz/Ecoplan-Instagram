import numpy as np, cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
W,H=2160,2700; k=W/3648
a=np.asarray(Image.open("alta/15310153.jpg").convert("RGB").crop((0,0,3648,4560)).resize((W,H),Image.LANCZOS)).astype(np.float32)/255
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def ss(a_,b_,x): t=np.clip((x-a_)/(b_-a_),0,1); return t*t*(3-2*t)
def lin(x): return np.power(np.clip(x,0,None),2.2)
def srgb(x): return np.power(np.clip(x,0,1),1/2.2)
S=3.0  # coordenadas medidas em 720x900
pol=(np.array([[34,760],[34,296],[60,290],[222,290],[236,250],[300,214],[340,212],[420,256],[519,312],[519,760]],np.float32)*S).astype(np.int32)
solido=np.zeros((H,W),np.uint8); cv2.fillPoly(solido,[pol],1)
esq=(np.array([[0,352],[96,384],[96,760],[0,760]],np.float32)*S).astype(np.int32); cv2.fillPoly(solido,[esq],1)
# modelo do céu: ajuste polinomial nas áreas só de céu
livre=np.ones((H,W),bool); livre[:, :int(350*S)]=False; livre[int(120*S):,:int(540*S)]=False; livre[int(590*S):]=False
livre|=((yy<int(120*S))&(xx>int(150*S))&(xx<int(700*S)))
ys,xs=np.nonzero(livre); idx=np.random.default_rng(0).choice(len(ys),60000); ys,xs=ys[idx],xs[idx]
def B(y,x): y=y/H; x=x/W; return np.stack([np.ones_like(x),x,y,x*y,x*x,y*y,x*x*y,y*y*x,y**3],-1)
co,*_=np.linalg.lstsq(B(ys.astype(np.float64),xs.astype(np.float64)),a[ys,xs].astype(np.float64),rcond=None)
ceu=(B(yy.astype(np.float64),xx.astype(np.float64))@co).astype(np.float32)
d=np.sqrt(((a-ceu)**2*np.array([1.0,1.2,.8],np.float32)).sum(2))
key=ss(.055,.15,d); key[int(600*S):]=1
al=np.maximum(key,cv2.GaussianBlur(solido.astype(np.float32),(0,0),1.6)); 
al=np.where((yy<int(320*S))&(xx>int(540*S)),0,al)      # céu limpo à direita
# ---- primeiro plano: folhas de soja em contraluz
f=np.asarray(Image.open("alta/33786764.jpg").convert("RGB")).astype(np.float32)/255
lf=f@np.array([.2126,.7152,.0722],np.float32)
fh,fw=lf.shape; kf=W/3300; x0=350
F=cv2.resize(f[:,x0:x0+3300],(W,int(fh*kf)),interpolation=cv2.INTER_AREA); LF=F@np.array([.2126,.7152,.0722],np.float32)
print("frente",F.shape,[round(float(v),2) for v in LF[::120,W//2]])
Image.fromarray((F*255).astype(np.uint8)).resize((F.shape[1]//2,F.shape[0]//2)).save("f_folhas.jpg")
np.save("silo_al.npy",al.astype(np.float16)); np.save("silo_a.npy",a.astype(np.float16))
v=np.hstack([cv2.resize(a,(720,900),interpolation=cv2.INTER_AREA),np.repeat(cv2.resize(al,(720,900),interpolation=cv2.INTER_AREA)[...,None],3,2)])
Image.fromarray((np.clip(v,0,1)*255).astype(np.uint8)).save("sv.jpg",quality=90)
# ---- montagem
HZ=1800                                            # horizonte da lavoura no quadro (2x)
fhz=640                                            # horizonte na foto das folhas (2x)
dy=HZ-fhz
FF=np.ones((H,W,3),np.float32); n=min(H-dy,F.shape[0]); FF[dy:dy+n]=F[:n]
if dy+n<H: FF[dy+n:]=F[-1:]*0
LFF=FF@np.array([.2126,.7152,.0722],np.float32)
af=1-ss(.52,.80,LFF); af=np.where(yy>HZ+26,1,af); af=np.where(yy<HZ-120,0,af); af=cv2.GaussianBlur(af.astype(np.float32),(0,0),1.1)
# corrige a borda direita do silo grande
pol2=(np.array([[300,214],[340,212],[420,256],[526,310],[526,760],[300,760]],np.float32)*S).astype(np.int32); q=np.zeros((H,W),np.uint8); cv2.fillPoly(q,[pol2],1)
al=np.maximum(al,cv2.GaussianBlur(q.astype(np.float32),(0,0),1.2)); 
# luz geral
g=lin(a)*1.34; g=g*np.array([1.02,1.0,.98],np.float32); g=g/(1+g*.20)
fl=lin(FF)*2.7*np.array([1.10,1.0,.72],np.float32); fl=fl+np.array([.0035,.0075,.004],np.float32); fl=fl/(1+fl*.35)
# brilho quente vindo da direita sobre a lavoura do fundo
br=np.exp(-((yy-HZ)/90)**2)*ss(300,2160,xx); 
g=g+(np.exp(-((yy-HZ)/420)**2)*.16*ss(900,2160,xx))[...,None]*np.array([1,.72,.42],np.float32)
fl=fl*(1+.9*br[...,None])+ (br*.10)[...,None]*np.array([1,.70,.36],np.float32)
im=g*(1-af[...,None])+fl*af[...,None]
pe=ss(HZ+60,HZ+520,yy)[...,None]; im=im*(1-.50*pe)
esqd=(np.exp(-((yy-2230)/330)**2)*(1-ss(900,1700,xx)))[...,None]; im=im*(1-.45*esqd)
cl=np.exp(-((yy-2440)/210)**2-((xx-1760)/360)**2)[...,None]; im=im*(1-.45*cl)
o=srgb(im); l=(o@np.array([.2126,.7152,.0722],np.float32))[...,None]; o=np.clip(l+(o-l)*1.10,0,1)
fr=np.maximum(al,af); 
Image.fromarray((o*255+.5).astype(np.uint8)).save("arte/silo_fundo.jpg",quality=92)
Image.fromarray((np.dstack([o,np.clip(fr,0,1)])*255+.5).astype(np.uint8),"RGBA").save("arte/silo_frente.png")
