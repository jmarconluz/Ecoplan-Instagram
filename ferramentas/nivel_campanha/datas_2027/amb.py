"""31/01 Dia do Engenheiro Ambiental: rio que corre pela mata ate o amanhecer. Foto Pexels 40600589 + ceu 13169763"""
from kit import *
fmt=sys.argv[1]; S=float(sys.argv[2]) if len(sys.argv)>2 else 1
G={"feed":dict(W=1080,H=1350,hor=612,lf=1150,ox=-22,sol=(313,580),l1=(64,1016,190,358),l2=(84,996,392,560)),
   "story":dict(W=1080,H=1920,hor=900,lf=1330,ox=-90,sol=(313,868),l1=(64,1016,430,612),l2=(84,996,650,832)),
   "google":dict(W=1200,H=900,hor=512,lf=1290,ox=58,sol=(940,470),l1=(64,812,244,352),l2=(78,798,374,480))}[fmt]
T=Tela(G["W"],G["H"],S); hor=G["hor"]; sx,sy=G["sol"]; X,Y=T.X,T.Y; r=np.hypot(X-sx,Y-sy)
K=ceu_azul(T,hor,p=.40,top="#1173b4",mid="#a5dbe6",low="#ffdcae",foto="alta/13169763.jpg",corte=1840,manchas=(),esp=fmt!="google",zoom=1.2 if fmt=="google" else 1.0,x0=-83 if fmt=="google" else None); rai=T.raios(sx,sy); K=screen(K,(T.blur(rai*np.exp(-r/520)*smooth(r,24,170),3)*.30)[...,None]*c("#ffe6b0")); K=brilho_sol(T,K,sx,sy,.74,("#ffcf9e","#ffb878"),hor,("#ffffff","#fff8ea","#ffe6c4","#ffcfa0"))
N=np.maximum(T.texto("ENGENHEIRO",*G["l1"],peso=660,larg=72,esp=86),T.texto("AMBIENTAL",*G["l2"],peso=660,larg=72,esp=86)); n1=T.texto("ENGENHEIRO",*G["l1"],peso=660,larg=72,esp=86); n2=T.texto("AMBIENTAL",*G["l2"],peso=660,larg=72,esp=86)
K=T.letra(K,n1,G["l1"][2]-20,G["l1"][3]+230,"#043b2a","#128a4e",some=(.90,1.5),forca=.8,sol=(sx,sy)); K=T.letra(K,n2,G["l2"][2]-90,G["l2"][3]+60,"#075c37","#1c9a58",some=(.80,1.12),forca=.8,sol=(sx,sy))
# mata e rio
im=rd("alta/40600589.jpg"); im=limpa(im,[(1622,3830,46,120)],15); hy=.158; F=T.foto(im,G["ox"],hor-hy*G["lf"]*im.shape[0]/im.shape[1],G["lf"]); L=F@LU
fx=(L-T.blur(L,34)); st=F.max(-1)-F.min(-1); w=T.blur(smooth(fx,.03,.16)*smooth(L,.40,.62)*(1-smooth(st,.16,.34))*smooth(Y,hor+20,hor+70)*(1-smooth(Y,hor+430,hor+560)),2.0)   # fiapos de nevoa: suaviza para nao parecer fumaca
base=T.blur(F,16)*.90; F=mix(F,mix(base,F*(.70),.45),(w*.88)[...,None]); L=F@LU; pr=smooth(Y,hor,hor+520)
rio=smooth(F[...,0]-F[...,1],-.005,.05)*smooth(L,.42,.60)*smooth(Y,hor+90,hor+150); rio=T.blur(cv2.morphologyEx(rio.astype(np.float32),cv2.MORPH_CLOSE,np.ones((int(9*S)|1,int(9*S)|1))),1.2)
g=(F**1.12)*mix(np.array([1.00,1.02,.94],np.float32),np.array([.82,.98,.66],np.float32),pr[...,None])
ql=np.exp(-(np.hypot((X-sx)/520,(Y-hor)/300))**1.5); hi=smooth(L,.28,.66); g=g*(1+ql[...,None]*np.array([.40,.34,.26],np.float32)*(.30+.80*hi[...,None])); g=screen(g.clip(0,1),(ql**1.3*.20)[...,None]*c("#fff1e0"))
ag=mix(c("#cfe6ea"),c("#7fb4c4"),smooth(Y,hor+140,hor+760)[...,None])*(.72+.55*smooth(L,.45,.85))[...,None]; ag=screen(ag,(np.exp(-((Y-hor-250)/210)**2)*.38)[...,None]*c("#ffd89a")); g=mix(g,ag.clip(0,1),(rio*.90)[...,None])   # rio reflete o ceu
ms=1-smooth(Y,hor-6,hor+26); ceuf=smooth(F[...,2]-F[...,1],-.03,.05)*smooth(L,.50,.66)*(1-smooth(Y,hor+30,hor+90)); ms=np.maximum(ms,ceuf*.9); img=mix(g,K,ms[...,None])
for dy,s_,a in ((8,26,.62),(60,48,.34),(150,70,.16)):       # nevoa em camadas
    nv=np.exp(-((Y-hor-dy)/s_)**2)*(.55+.45*np.exp(-(np.abs(X-sx)/420)**2))*a; img=mix(img,np.broadcast_to(mix(c("#e9f2f0"),c("#fff6ea"),np.exp(-(np.abs(X-sx)/420)**2)[...,None]),img.shape),nv[...,None])
img=screen(img,(T.blur(rai*np.exp(-r/420)*smooth(r,24,170),3)*.18)[...,None]*c("#ffe0a6")); img=screen(img,(np.exp(-r/210)*.16)[...,None]*c("#ffc470")); img=screen(img,T.estrela(sx,sy,.34))
# base para o texto
bs=(smooth(Y,hor+150,hor+560)*.62)[...,None]; img=mix(img,img*np.array([.26,.42,.30],np.float32)+c("#03150b")*.5,bs*.92)
T.grava(T.acaba(img,sat=1.06),f"amb_{fmt}")
