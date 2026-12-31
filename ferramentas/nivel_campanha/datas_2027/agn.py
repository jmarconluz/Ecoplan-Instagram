"""12/10 Dia do Engenheiro Agronomo: palavra gigante atras da mata, lavoura em linhas e agronomo de costas. Fotos Unsplash 1782768752540 (lavoura e ceu) e Pexels 9118920 (homem, de costas)"""
from kit import *
fmt=sys.argv[1]; S=float(sys.argv[2]) if len(sys.argv)>2 else 1
G={"feed":dict(W=1080,H=1350,hor=742,lf=1330,vx=552,man=(30,604,.302),l=(52,1028,262,604)),
   "story":dict(W=1080,H=1920,hor=1064,lf=1500,vx=560,man=(-34,884,.430),l=(52,1028,500,900)),
   "google":dict(W=1200,H=900,hor=604,lf=1290,vx=610,man=(-14,318,.290),l=(350,1150,254,450))}[fmt]
T=Tela(G["W"],G["H"],S); hor=G["hor"]; X,Y=T.X,T.Y
F0=rd("agn_campo.png"); A0=np.load("agn_arv.npz")["m"].astype(np.float32)/255; k=G["lf"]/3400; hy=3950*.68; ox=G["vx"]-2575*.68*k; oy=hor-hy*k
F=T.foto(F0,ox,oy,G["lf"]); A=T.foto(A0,ox,oy,G["lf"]); L=F@LU
# ceu da propria foto, mais fundo no alto e dourado no horizonte
t=smooth(Y,hor-620,hor-60)[...,None]; tom=np.where(t<.55,mix(c("#0b4f8c"),c("#8cc6dc"),t/.55),mix(c("#8cc6dc"),c("#ffd9a0"),(t-.55)/.45)); d=(L-T.blur(L,55))[...,None]
K=(F**.92*1.02)*.50+(tom+d*np.array([1.7,1.45,1.15],np.float32)*1.35)*.50; K=screen(K.clip(0,1),(np.exp(-(np.hypot((X-T.cw*.96)/520,(Y-hor+70)/210))**2)*.34)[...,None]*c("#ffca7a"))
if oy>0: K=mix(K,tom+(K-T.blur(K,40))*.6,(1-smooth(Y,oy-10,oy+120))[...,None])
# AGRONOMO, por tras das arvores
N=T.texto("AGRÔNOMO",*G["l"],peso=640,larg=70,esp=84); y0,y1=G["l"][2:]; K=T.letra(K,N,y0-90,y1+40,"#fffdf4","#ffcf7d",some=(1.0,1.6),luz="#fff7df",nuvem=.04,sombra=.46,forca=.55)
nv=np.exp(-((Y-y1+6)/46)**2)*.42; K=mix(K,np.broadcast_to(c("#ffe2b4"),K.shape),nv[...,None])
# arvores e lavoura em luz dourada
g=(F**.86); hi=smooth(F@LU,.10,.42); g=g*mix(np.array([.92,.98,.86],np.float32),np.array([1.62,1.36,.86],np.float32),hi[...,None]); dist=np.exp(-((Y-hor)/120)**2); g=screen(g.clip(0,1),(dist*.16)[...,None]*c("#ffc879"))
g=screen(g,(np.exp(-(np.hypot((X-T.cw*1.0)/620,(Y-hor-60)/300))**2)*.20)[...,None]*c("#ffb95c")); img=mix(K,g,A[...,None])
# agronomo de costas, virado para a lavoura
z=np.load("agn.npz"); M=z["m"].astype(np.float32)/255; a,b,p,q=z["cx"]; P=rd("alta/9118920.jpg")[a:b,p:q]; P=P[:,::-1]; M=M[:,::-1]; mx,my,mk=G["man"]; w,h=P.shape[1]*mk*S,P.shape[0]*mk*S; P=rs(P,w,h); M=rs(M,w,h); M=smooth(M,.42,.94); P=T.cola(P,mx-250*mk,my-42*mk); M=T.cola(M,mx-250*mk,my-42*mk)
C=P**.88*1.42*np.array([1.10,1.00,.86],np.float32); lm=(C@LU)[...,None]; C=C*(1/(1+.55*lm))*1.12; C=mix(C,C*np.array([1.02,1.0,.90],np.float32),.6); lado=smooth(X,mx+60*mk,mx+1080*mk); C=C*(.80+.46*lado)[...,None]*mix(np.array([.94,.98,1.06],np.float32),np.array([1.13,1.02,.86],np.float32),lado[...,None])
sb=T.blur(M,16)*(1-M)*.30; img=img*(1-(sb*smooth(Y,my+90,my+260))[...,None]); img=mix(img,C.clip(0,1),M[...,None])
img=screen(img,(T.rim(M,.94,-.34,((1.6,.55),(10,.34),(30,.16)),n=3.2)*.72)[...,None]*c("#ffcf86")); img=screen(img,(T.rim(M,-.9,-.42,((1.6,.5),(8,.2)),n=3.2)*.26)[...,None]*c("#b9d9ec"))
# base para o texto
bs=smooth(Y,hor+(0 if fmt=='google' else -10 if fmt=='story' else 20),hor+(130 if fmt=='google' else 210 if fmt=='story' else 330))*(.40+.42*smooth(X,T.cw*.36,T.cw*.60)); img=mix(img,img*np.array([.26,.36,.24],np.float32)+c("#04140a")*.42,(bs*.94)[...,None])
T.grava(T.acaba(img,sat=1.07,vin=.28,contr=.26),f"agn_{fmt}")
