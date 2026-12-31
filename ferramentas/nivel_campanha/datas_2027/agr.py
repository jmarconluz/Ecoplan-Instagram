"""28/07 Dia do Agricultor: dupla exposicao, a lavoura nasce do agricultor. Fotos Pexels 32601600 (silhueta) e 1905054 (ceu), Unsplash 1586771107445 (plantas novas)"""
from kit import *
fmt=sys.argv[1]; S=float(sys.argv[2]) if len(sys.argv)>2 else 1
G={"feed":dict(W=1080,H=1350,hor=930,lf=1560,vx=560,h=(322,-86,.98),sol=(1012,866),l=(56,1024,206,424),fim=(1010,1230)),
   "story":dict(W=1080,H=1920,hor=1290,lf=1700,vx=540,h=(268,196,1.08),sol=(1016,1216),l=(56,1024,430,664),fim=(1390,1640)),
   "google":dict(W=1200,H=900,hor=560,lf=1500,vx=430,h=(520,-186,.90),sol=(1160,500),l=(60,846,242,404),fim=(620,780))}[fmt]
T=Tela(G["W"],G["H"],S); hor=G["hor"]; sx,sy=G["sol"]; X,Y=T.X,T.Y; r=np.hypot(X-sx,Y-sy)
# ceu: antes do sol nascer
ca=rd("alta/1905054.jpg")[330:3420]; e=max(T.cw/ca.shape[1],(hor+4)/ca.shape[0]); K=T.foto(ca,(T.cw-ca.shape[1]*e)/2,hor+4-ca.shape[0]*e,ca.shape[1]*e); K=T.blur(K,.8); t=(Y/hor).clip(0,1)[...,None]
tom=np.where(t<.40,mix(c("#134a6b"),c("#8a8fa6"),t/.40),np.where(t<.72,mix(c("#8a8fa6"),c("#f39a78"),(t-.40)/.32),mix(c("#f39a78"),c("#ffc163"),(t-.72)/.28))); d=(K@LU-T.blur(K@LU,70))[...,None]
K=(K**.80*1.10)*.52+(tom+d*np.array([1.5,1.25,1.0],np.float32)*1.5)*.48; rai=T.raios(sx,sy,suav=5); K=screen(K.clip(0,1),(T.blur(rai*np.exp(-r/460)*smooth(r,30,170),3)*.26)[...,None]*c("#ffd89a")); K=brilho_sol(T,K,sx,sy,.92,("#ffa850","#ff8a2c"),hor)
# AGRICULTOR em luz, atras do chapeu
N=T.texto("AGRICULTOR",*G["l"],peso=640,larg=70,esp=84); K=T.letra(K,N,G["l"][2]-40,G["l"][3]+120,"#fffdf6","#ffe2b4",some=(1.1,1.9),luz="#fff6dc",nuvem=.05,sombra=.42,forca=.5)
# lavoura
F0=rd("alta/u1586771107445-d3ca888129ff.jpg"); k=G["lf"]/5000; F=T.foto(F0,G["vx"]-2310*k,hor-752*k,G["lf"]); L=F@LU; pr=smooth(Y,hor,hor+430)
g=(F**1.18)*mix(np.array([.92,.70,.50],np.float32),np.array([.60,.62,.42],np.float32),pr[...,None]); q=np.exp(-(np.hypot((X-sx)/760,(Y-hor)/430))**1.4); g=g*(1+(q*smooth(L,.30,.75))[...,None]*np.array([1.05,.60,.16],np.float32)); g=screen(g.clip(0,1),(q**1.4*.26)[...,None]*c("#ff8a34"))
ms=1-smooth(Y,hor-3,hor+12); img=mix(g,K,ms[...,None])
nv=np.exp(-((Y-hor-4)/22)**2)*(.30+.62*np.exp(-((X-sx)/420)**2)); img=mix(img,np.broadcast_to(mix(c("#c98a63"),c("#ffc877"),np.exp(-((X-sx)/420)**2)[...,None]),img.shape),(nv*.85)[...,None])
# agricultor: silhueta que vira lavoura
hx,hy,hk=G["h"]; esc=hk*1320/5184*S; P=rd("alta/32601600.jpg"); M=np.load("agr.npz")["m"].astype(np.float32)/255; w,h=3456*esc,5184*esc; M=T.cola(rs(M,w,h),hx,hy); P=T.cola(rs(P,w,h),hx,hy); fa,fb=G["fim"]
lc=(P@LU)[...,None]; lc=T.blur(lc[...,0],1.5)[...,None]; tx=np.clip(lc*5.2-.10,0,.62)*smooth(Y,hy+690*hk,hy+780*hk)[...,None]; C=mix(c("#0c1a22"),c("#2b1c17"),smooth(Y,hy+430*hk,hy+1150*hk)[...,None])*(.62+tx*1.5)+tx*np.array([.10,.07,.05],np.float32)
vz=T.foto(F0,sx-60-2310*k*1.25-250,(hy+930*hk)-752*k*1.25,G["lf"]*1.25); vz=(vz**1.25)*np.array([.78,.70,.42],np.float32); lv=vz@LU; yi=hy+930*hk; di=np.exp(-(np.hypot((X-(hx+520*hk))/330,(Y-yi)/150))**2)       # dentro do peito: luz do amanhecer e linhas de plantas
vz=np.where((Y<yi)[...,None],0,vz); den=smooth(Y,yi-14,yi+150)*.92; C=screen(mix(C,vz,den[...,None]),(di*.60)[...,None]*c("#ff9a3c"))
fade=1-smooth(Y,fa,fb); img=mix(img,C.clip(0,1),(M*fade)[...,None])
dx,dy=(sx-X),(sy-Y); dd=np.hypot(dx,dy)+1; ux=.55*dx/dd+.45*.95; uy=.55*dy/dd-.45*.30; un=np.hypot(ux,uy); rm=T.rim(M,ux/un,uy/un)*fade
img=screen(img,(rm*(.62+.75*np.exp(-r/520)))[...,None]*c("#ffc475")); img=screen(img,(T.rim(M,-.75,-.66,((1.4,.8),(6,.3)))*fade*.42)[...,None]*c("#a9c6d8"))
img=screen(img,(np.exp(-r/230)*.30*(1-.45*M*fade))[...,None]*c("#ffb256")); img=screen(img,T.estrela(sx,sy,.50,"#fff0c8",(210,120)))
# poeira dourada
po=np.zeros((T.H,T.W),np.float32)
for i in range(150):
    px=T.rng.normal(sx-120,330); py=T.rng.normal(hor-10,190); pr_=T.rng.uniform(.9,3.6)**1.25; am=T.rng.uniform(.10,.5)
    if 0<px<T.cw and 0<py<T.ch: cv2.circle(po,(int(px*S*8),int(py*S*8)),int(pr_*S*8),float(am),-1,cv2.LINE_AA,3)
img=screen(img,(T.blur(po,1.1)*.7*(1-.9*M)*smooth(Y,hor-430,hor-250))[...,None]*c("#ffcf86"))
bs=np.maximum(smooth(Y,hor+(-24 if fmt=='google' else 30),hor+(110 if fmt=='google' else 260))*(.86 if fmt=='google' else .80)*(1-.35*smooth(X,T.cw*.55,T.cw*.95)),smooth(Y,fb-60,T.ch)*.6); img=mix(img,img*np.array([.34,.27,.21],np.float32)+c("#120904")*.35,bs[...,None])
T.grava(T.acaba(img,sat=1.05,vin=.30),f"agr_{fmt}")
