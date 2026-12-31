"""26/05 Barreiras, 136 anos: o numero em ouro erguido na terra preparada, sol nascendo e sombra comprida. Foto Pexels 12635776; numero e sombra feitos por codigo"""
from kit import *
fmt=sys.argv[1]; S=float(sys.argv[2]) if len(sys.argv)>2 else 1
G={"feed":dict(W=1080,H=1350,lf=1330,o=(-240,0),l=(56,1024,212,408),n=(116,800,548,946),e=26,tx=(1040,1190)),
   "story":dict(W=1080,H=1920,lf=1860,o=(-672,-28),l=(56,1024,436,644),n=(116,806,836,1276),e=30,tx=(1330,1460)),
   "google":dict(W=1200,H=900,lf=1420,o=(-150,-409),l=(62,1138,232,352),n=(664,962,382,592),e=15,tx=(560,660))}[fmt]
T=Tela(G["W"],G["H"],S); X,Y=T.X,T.Y; lf=G["lf"]; ox,oy=G["o"]; hor=.6655*lf+oy; sx,sy=.8308*lf+ox,.6305*lf+oy; r=np.hypot(X-sx,Y-sy)
f0=limpa(rd("alta/12635776.jpg"),[(1380,3018,44,30)]); F=T.foto(f0,ox,oy,lf); L=F@LU
# ceu: nuvens com mais profundidade, dourado no horizonte
t=smooth(Y,oy,hor)[...,None]; d=(L-T.blur(L,46))[...,None]; tom=np.where(t<.62,mix(c("#0a3f78"),c("#5f8fb8"),t/.62),mix(c("#5f8fb8"),c("#ffc56e"),(t-.62)/.38)); hi=smooth(L,.38,.72)[...,None]
K=F**.90*1.04; K=K*.62+(tom*(.62+.62*smooth(L,.18,.70))[...,None]+d*np.array([1.7,1.25,.85],np.float32)*1.0)*.38; K=K*(1+hi*np.array([.10,.03,-.05],np.float32)); K=brilho_sol(T,K.clip(0,1),sx,sy,.62,("#ffb95c","#ff9a30"),hor)
rai=T.raios(sx,sy,suav=5); K=screen(K,(T.blur(rai*np.exp(-r/430)*smooth(r,40,170),3)*.30)[...,None]*c("#ffdc9a"))
# BARREIRAS no ceu
if fmt=='google': K=K*(1-.30*np.exp(-(np.abs(Y-250)/170)**2.4))[...,None]
N=T.texto("BARREIRAS",*G["l"],peso=660,larg=74,esp=78); K=T.letra(K,N,G["l"][2]-30,G["l"][3]+70,"#fffdf4","#ffdc9c",some=(1.1,1.9),luz="#fff8e2",nuvem=.04,sombra=.55,forca=.55)
# terra
g=F**.96*np.array([1.16,1.02,.86],np.float32); q=np.exp(-(np.hypot((X-sx)/520,(Y-hor)/330))**1.3); g=g*(1+(q*smooth(L,.12,.5))[...,None]*np.array([1.25,.78,.24],np.float32)); g=screen(g.clip(0,1),(q**1.5*.20)[...,None]*c("#ff9c36"))
chao=smooth(Y,hor-26,hor+10); img=mix(K,g,chao[...,None])
# 136: frente, lateral e sombra no chao
nx0,nx1,ny0,ny1=G["n"]; M=T.texto("136",nx0,nx1,ny0,ny1,peso=900,larg=88,esp=60); base=ny1; e=G["e"]; n=max(6,int(e*S)); lat=np.zeros_like(M); prof=np.zeros_like(M)
for i in range(n,0,-1):
    z=i/n; m=np.roll(np.roll(M,int(round(e*z*S)),1),-int(round(e*.26*z*S)),0); prof=np.where(m>.5,z,prof); lat=np.maximum(lat,m)
lat=np.clip(lat-M,0,1); tudo=np.maximum(M,lat); yy=np.maximum(Y-hor,1.0); fr=(base-hor)/yy; xb=(sx+(X-sx)*fr)*S; hb=(base-(ny1-ny0)*1.18*(1-fr))*S; so=cv2.remap(tudo,xb.astype(np.float32),hb.astype(np.float32),cv2.INTER_LINEAR,borderValue=0)*(Y>base-1); ds=smooth(Y,base,base+330); so=T.blur(so,1.6)*(1-ds)+T.blur(so,8)*ds
img=img*(1-(so*(.74-.30*ds))[...,None]*np.array([.92,1.0,1.04],np.float32)); ct=np.exp(-((Y-base-3)/7)**2)*T.blur(tudo,6); img=img*(1-(ct*.55*smooth(Y,base-6,base+2))[...,None])
h=((Y-ny0)/(ny1-ny0)).clip(0,1)[...,None]; ru=cv2.GaussianBlur(T.rng.normal(0,1,(T.H,T.W)).astype(np.float32),(0,0),sigmaX=26*S,sigmaY=.8*S); ru=ru/(ru.std()+1e-6)
fr_=np.where(h<.5,mix(c("#d79a45"),c("#a3682a"),h/.5),mix(c("#a3682a"),c("#54300f"),(h-.5)/.5))*(1+.020*ru[...,None]); fr_=fr_*(1+.75*np.exp(-r/330))[...,None]; la=mix(c("#ffe2a0"),c("#ff9f3a"),smooth(h[...,0],.15,1)[...,None])*(1.05-.30*prof)[...,None]
img=mix(img,la.clip(0,1),lat[...,None]); img=mix(img,fr_.clip(0,1),M[...,None])
img=screen(img,(T.rim(M,.93,-.36,((2.2,1.0),(9,.42),(24,.18)))*.95)[...,None]*c("#ffe3a4")); img=screen(img,(T.rim(M,-.80,-.60,((1.8,.7),(8,.22)))*.42)[...,None]*c("#d7e6f2"))
# luz do sol por cima
img=screen(img,(np.exp(-r/46)*.55+np.exp(-r/170)*.34+np.exp(-r/420)*.16)[...,None]*c("#ffbe62")); img=screen(img,T.estrela(sx,sy,.62,"#fff1cc",(250,140),14,.11))
po=np.zeros((T.H,T.W),np.float32)
for i in range(150):
    px,py=T.rng.normal(sx-190,340),T.rng.normal(hor-60,190); q_=T.rng.uniform(.8,3.2)**1.2; cv2.circle(po,(int(px*S*8),int(py*S*8)),int(q_*S*8),float(T.rng.uniform(.08,.5)),-1,cv2.LINE_AA,3)
img=screen(img,(T.blur(po,1.0)*.7*smooth(Y,G["l"][3]+10,G["l"][3]+90))[...,None]*c("#ffd48a"))
a,b=G["tx"]; bs=smooth(Y,a,b)*.74; img=mix(img,img*np.array([.40,.34,.28],np.float32)+c("#140a04")*.34,bs[...,None])
T.grava(T.acaba(img,sat=1.08,vin=.30,contr=.24),f"bar_{fmt}")
