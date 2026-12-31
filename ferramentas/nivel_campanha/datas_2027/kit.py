"""Kit das cenas de data especial (padrao 2027, nivel de campanha)."""
import sys,cv2,numpy as np
from PIL import Image,ImageFont,ImageDraw
Image.MAX_IMAGE_PIXELS=None
LU=np.array([.299,.587,.114],np.float32)
def c(h): h=h.lstrip("#"); return np.array([int(h[i:i+2],16) for i in (0,2,4)],np.float32)/255
def rd(p): return cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB).astype(np.float32)/255
def smooth(a,lo,hi): t=((a-lo)/(hi-lo)).clip(0,1); return t*t*(3-2*t)
def screen(a,b): return 1-(1-a)*(1-np.clip(b,0,1))
def mix(a,b,m): return a*(1-m)+b*m
def rs(a,w,h): return cv2.resize(a,(int(round(w)),int(round(h))),interpolation=cv2.INTER_AREA if a.shape[1]>w else cv2.INTER_CUBIC).clip(0,1)
def limpa(im,cx,r=9):
    """apaga manchas/aves: (x,y,meia largura,meia altura) em pixels da foto"""
    for x,y,w,h in cx:
        x0,y0,x1,y1=max(0,int(x-w*1.7)),max(0,int(y-h*1.7)),min(im.shape[1],int(x+w*1.7)),min(im.shape[0],int(y+h*1.7)); m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.ellipse(m,(int(x-x0),int(y-y0)),(int(w),int(h)),0,0,360,255,-1)
        im[y0:y1,x0:x1]=cv2.inpaint((im[y0:y1,x0:x1]*255).astype(np.uint8),m,r,cv2.INPAINT_TELEA).astype(np.float32)/255
    return im
class Tela:
    def __init__(s,W,H,S,semente=27):
        s.cw,s.ch,s.S=W,H,S; s.W,s.H=int(W*S),int(H*S); s.rng=np.random.default_rng(semente); yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32); s.xx,s.yy=xx,yy; s.X,s.Y=xx/S,yy/S
    def blur(s,a,r): return cv2.GaussianBlur(a,(0,0),max(r*s.S,.3))
    def cola(s,a,x,y,val=0):
        o=np.full((s.H,s.W)+a.shape[2:],val,np.float32); x0,y0=int(round(x*s.S)),int(round(y*s.S)); sx,sy=max(0,-x0),max(0,-y0); dx,dy=max(0,x0),max(0,y0); w=min(s.W-dx,a.shape[1]-sx); h=min(s.H-dy,a.shape[0]-sy)
        if w>0 and h>0: o[dy:dy+h,dx:dx+w]=a[sy:sy+h,sx:sx+w]
        return o
    def foto(s,im,x,y,larg):          # foto na tela, borda repetida por espelho
        k=larg*s.S/im.shape[1]; im=rs(im,im.shape[1]*k,im.shape[0]*k); w,h=im.shape[1]-1,im.shape[0]-1; Mx=np.abs(s.xx-x*s.S); Mx=np.where(Mx>w,np.abs(2*w-Mx),Mx); My=np.abs(s.yy-y*s.S); My=np.where(My>h,np.abs(2*h-My),My)
        return cv2.remap(im,Mx.astype(np.float32),My.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    def texto(s,t,x0,x1,y0,y1,peso=520,larg=66,esp=70,fonte="../ano_novo_2027/fontes/NotoSerifDisplay.ttf"):   # palavra esticada na caixa (css)
        f=ImageFont.truetype(fonte,1400)
        try: f.set_variation_by_axes([peso,larg])
        except Exception: pass
        base=f.getbbox("H"); tp,bs=base[1],base[3]; g=[]
        for ch in t:
            b=f.getbbox(ch); m=Image.new("L",(b[2]-b[0]+20,2600),0); ImageDraw.Draw(m).text((10-b[0],600),ch,font=f,fill=255); a=np.asarray(m,np.float32)/255; cx=np.nonzero(a.max(0)>.02)[0]; g.append(a[:,cx[0]:cx[-1]+1])
        tot=sum(a.shape[1] for a in g)+esp*(len(g)-1); o=np.zeros((2600,tot),np.float32); x=0
        for a in g: o[:,x:x+a.shape[1]]=a; x+=a.shape[1]+esp
        top,bot=600+tp,600+bs; ky=(y1-y0)*s.S/(bot-top); kx=(x1-x0)*s.S/tot; o=cv2.resize(o,(max(1,int(round(tot*kx))),max(1,int(round(2600*ky)))),interpolation=cv2.INTER_AREA)
        return s.cola(o,x0,y0-top*ky/s.S)
    def raios(s,sx,sy,suav=4.5,pot=2.0,n=720):
        an=np.arctan2(s.Y-sy,s.X-sx); b=s.rng.random(n).astype(np.float32); b=cv2.GaussianBlur(np.r_[b,b,b][None],(0,0),suav)[0][n:2*n]; b=((b-b.min())/(b.max()-b.min()))**pot
        return np.interp(((an+np.pi)/(2*np.pi)*n).ravel(),np.arange(n),b).reshape(s.H,s.W).astype(np.float32)
    def letra(s,K,N,y0,y1,corA,corB,some=(.46,.97),luz="#ffe3a3",nuvem=.30,sol=None,sombra=.22,forca=.95):   # palavra que nasce na luz: cheia no alto, some embaixo
        nt=smooth(s.Y,y0,y1); cn=mix(c(corA),c(corB),smooth(nt,.05,.75)[...,None]); L=K@LU; nv=smooth(L-s.blur(L,40),.02,.22); a=N*(1-smooth(nt,*some))*(1-nuvem*nv)
        if sol: r=np.hypot(s.X-sol[0],s.Y-sol[1]); cn=cn*(1+.5*np.exp(-r/360)[...,None]); a=a*(1-.5*np.exp(-(r/170)**2))
        q=int(3*s.S); Nb=s.blur(N,1.2); lz=np.clip(Nb-np.roll(np.roll(Nb,-q,1),-q,0),0,1)*N; sb=np.clip(s.blur(np.roll(np.roll(N,int(6*s.S),0),int(-5*s.S),1),9)-N,0,1)*sombra*(1-nt)
        K=K*(1-sb[...,None]); K=mix(K,cn,a[...,None]); return screen(K,(lz*forca*(1-smooth(nt,some[0]-.04,some[1]-.05)))[...,None]*c(luz))
    def estrela(s,sx,sy,f=.42,cor="#fff1cf",comp=(170,100),n=12,giro=.13):
        e=np.zeros((s.H,s.W),np.float32)
        for i in range(n):
            t=i*2*np.pi/n+giro; d=np.abs(-(s.X-sx)*np.sin(t)+(s.Y-sy)*np.cos(t)); l=(s.X-sx)*np.cos(t)+(s.Y-sy)*np.sin(t); e+=np.where(l>0,np.exp(-(d/(1.1+l*.012))**2)*np.exp(-l/(comp[i%2]*.42)),0)
        return (s.blur(e,.8)*f)[...,None]*c(cor)
    def rim(s,M,ux,uy,larg=((1.6,.95),(7,.42),(20,.20)),n=2.2,pot=1.0):   # luz de contorno lisa: distancia ate a borda x lado do sol
        D=cv2.distanceTransform((M>.5).astype(np.uint8),cv2.DIST_L2,5)/s.S; o=np.zeros_like(M)
        for w,a in larg:
            b=s.blur(M,max(n,w*.55)); gx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(b,cv2.CV_32F,0,1,ksize=3); g=np.hypot(gx,gy)+1e-6; o+=a*np.exp(-D/w)*np.clip(-(gx*ux+gy*uy)/g,0,1)**pot*smooth(g/(g.max()+1e-6),.02,.22)
        return s.blur(o,.6)*M
    def acaba(s,img,sat=1.03,contr=.22,nit=.34,brilho=.55,vin=.26,grao=.007,cy=.46):
        br=np.clip(img-.72,0,1); img=screen(img,s.blur(br,22)*brilho); d=img-s.blur(img,2.2); img=img+d*nit; l=(img@LU)[...,None]; img=(l+(img-l)*sat).clip(0,1); img=mix(img,img*img*(3-2*img),contr)
        v=1-vin*smooth(np.hypot((s.X-s.cw/2)/s.cw,(s.Y-s.ch*cy)/s.ch),.42,.80); return (img*v[...,None]+s.rng.normal(0,grao,(s.H,s.W,1)).astype(np.float32)).clip(0,1)
    def grava(s,img,nome): cv2.imwrite(f"arte/{nome}.png",cv2.cvtColor((img.clip(0,1)*255+.5).astype(np.uint8),cv2.COLOR_RGB2BGR)); print(nome,img.shape)
def ceu_azul(T,hor,p=.42,top="#0a66ad",mid="#93d0e4",low="#ffc468",det=1.9,foto="alta/13463274.jpg",corte=2088,manchas=((1858,1428,56,86),(735,1845,96,70),(1165,2090,34,34),(1460,2050,34,26),(780,415,26,26)),alt=700,esp=False,zoom=1.0,x0=None):
    ca=limpa(rd(foto),manchas)[:corte]; ca=ca[:,::-1] if esp else ca; e=max(T.cw/ca.shape[1],hor*.86/ca.shape[0])*1.02*zoom; K=T.foto(ca,T.cw-ca.shape[1]*e if x0 is None else x0,hor-ca.shape[0]*e,ca.shape[1]*e); m=cv2.medianBlur((K*255).astype(np.uint8),2*int(9*T.S)+1).astype(np.float32)/255; K=np.maximum(K,m-.055)
    L=K@LU; t=smooth(T.Y,hor-min(alt,hor+15),hor+6)[...,None]; A,B,C=c(top),c(mid),c(low); g=np.where(t<.52,mix(A,B,t/.52),mix(B,C,(t-.52)/.48)); d=(L-T.blur(L,60))[...,None]
    return ((K**.82*1.06)*p+(g*(.80+.42*smooth(L,.15,.85))[...,None]+d*np.array([1.35,1.15,.95],np.float32)*det)*(1-p)).clip(0,1)
def brilho_sol(T,K,sx,sy,k=1.0,quente=("#ffa548","#ff8424"),hor=None,tons=("#fffef6","#fff2c8","#ffd070","#ff9f38")):
    r=np.hypot(T.X-sx,T.Y-sy); hor=hor or sy; q=np.exp(-(np.hypot((T.X-sx)/560,(T.Y-hor+6)/170))**2)[...,None]*k; K=mix(K,K*c(quente[0]),.58*q)+c(quente[1])*.14*q
    s=np.exp(-(r/30)**2)[...,None]*c(tons[0])*1.2+np.exp(-r/62)[...,None]*c(tons[1])*.85+np.exp(-r/140)[...,None]*c(tons[2])*.62+np.exp(-r/380)[...,None]*c(tons[3])*.46
    return screen(K.clip(0,1),s*k)
