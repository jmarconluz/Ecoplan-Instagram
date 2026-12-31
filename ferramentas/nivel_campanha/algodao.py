import numpy as np, cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
W,H=2160,2700
a=Image.open("alta/34281523.jpg").convert("RGB").crop((0,0,4000,5000)).resize((W,H),Image.LANCZOS); a=np.asarray(a).astype(np.float32)/255
m=np.asarray(Image.open("alg_isnet-general-use.png").resize((W,H),Image.BICUBIC)).astype(np.float32)/255
def ss(a_,b_,x): t=np.clip((x-a_)/(b_-a_),0,1); return t*t*(3-2*t)
m1=ss(.08,.62,m)
# interior sólido: fecha as partes translúcidas do algodão
b=(m>.30).astype(np.uint8); b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45)))
inn=cv2.erode(b,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))); inn=cv2.GaussianBlur(inn.astype(np.float32),(0,0),4)
# tira a parte de baixo (haste) da camada da frente, com saída suave
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
al=np.maximum(m1,inn)*(1-ss(1820,1960,yy))
def lin(x): return np.power(np.clip(x,0,None),2.2)
L=(a@np.array([.2126,.7152,.0722],np.float32))
g=lin(a)*1.10
# azul um pouco mais limpo e fundo levemente mais fechado para o branco do número aparecer
fundo=1-np.clip(al,0,1)
g=g*(1-.16*fundo*ss(0,1,1-np.clip(yy/1500,0,1)))[...,None]
g=g/(1+g*.10)
pe=ss(1640,2280,yy)[...,None]; verde=np.array([.004,.022,.011],np.float32)
g=g*(1-.90*pe)*(1-pe*(1-np.array([.80,1.0,.90],np.float32)))+verde*pe
o=np.power(np.clip(g,0,1),1/2.2); l=(o@np.array([.2126,.7152,.0722],np.float32))[...,None]; o=np.clip(l+(o-l)*1.06,0,1)
Image.fromarray((o*255+.5).astype(np.uint8)).save("arte/alg_fundo.jpg",quality=92)
Image.fromarray((np.dstack([o,np.clip(al,0,1)])*255+.5).astype(np.uint8),"RGBA").save("arte/alg_frente.png")
