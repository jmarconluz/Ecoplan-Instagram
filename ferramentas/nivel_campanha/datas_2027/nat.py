"""24/12 Feliz Natal: arvore do campo vira arvore de Natal, com caminho de lanternas. Foto Pexels 1128122 (arvore e caminho); luzes, estrela e lanternas desenhadas por codigo"""
from kit import *
fmt=sys.argv[1]; S=float(sys.argv[2]) if len(sys.argv)>2 else 1
# k: escala da foto (1000 px de largura = 1000*k), (ox,oy): canto
G={"feed":dict(W=1080,H=1350,k=1.34,o=(-196,-262),l=(56,1024,250,560),lan=1158),
   "story":dict(W=1080,H=1920,k=1.60,o=(-372,-158),l=(56,1024,486,800),lan=1404),
   "google":dict(W=1200,H=900,k=1.22,o=(66,-352),l=(62,770,246,452),lan=880)}[fmt]
T=Tela(G["W"],G["H"],S); X,Y=T.X,T.Y; k=G["k"]; ox,oy=G["o"]; hor=870*k+oy
def pt(x,y): return x*k+ox,y*k+oy
f0=rd("alta/1128122.jpg"); esc=3.712; F=T.foto(f0,ox,oy,1000*k); L=F@LU; u=(X-ox)/k; v=(Y-oy)/k      # u,v: coordenadas da foto (base 1000)
# mascara da arvore (nat_masc.py) e ceu refeito por tras dela
z=np.load("nat.npz"); m0=z["m"].astype(np.float32)/255; a0,a1,b0,b1=z["cx"]; X0_,Y0_=pt(a0,b0); mm=rs(m0,(a1-a0)*k*S,(b1-b0)*k*S); A=T.cola(mm,X0_,Y0_)
A2=(T.cola(rs(z['hull'].astype(np.float32)/255,(a1-a0)*k*S,(b1-b0)*k*S),X0_,Y0_)>.5).astype(np.float32); p_=max(2,int(round(6*S))); ql=cv2.resize(L,(T.W//p_,T.H//p_),interpolation=cv2.INTER_AREA); qm=cv2.dilate((cv2.resize(np.maximum(A2,smooth(v,756,762)*smooth(u,790,800)),(T.W//p_,T.H//p_),interpolation=cv2.INTER_AREA)>.02).astype(np.uint8),np.ones((3,3),np.uint8)); qi=cv2.inpaint((ql.clip(0,1)*255).astype(np.uint8),qm,5,cv2.INPAINT_NS).astype(np.float32)/255; qi=qi*(1-qm)+cv2.GaussianBlur(qi,(0,0),5)*qm; Ls=cv2.resize(cv2.GaussianBlur(qi,(0,0),1.2),(T.W,T.H),interpolation=cv2.INTER_CUBIC)
f2=T.blur(np.maximum(A2,smooth(v,756,762)*smooth(u,790,800)),7); Lc=L*(1-f2)+Ls*f2
# noite azul com resto de luz no horizonte
hs=hor-10; t=smooth(Y,hs-820,hs)[...,None]; tom=np.where(t<.5,mix(c("#030d24"),c("#0a2b60"),t/.5),np.where(t<.84,mix(c("#0a2b60"),c("#2b5c98"),(t-.5)/.34),mix(c("#2b5c98"),c("#cf9468"),(t-.84)/.16)))
nuv=T.blur(Lc,1.0); d=(nuv-T.blur(nuv,90))*(1-.62*smooth(Y,hs-330,hs-60)); K=(tom*(.72+.52*smooth(nuv,.12,.85))[...,None]+d[...,None]*np.array([.46,.66,1.0],np.float32)*.80).clip(0,1)
cx,cy=pt(700,745); K=screen(K,(np.exp(-(np.hypot((X-cx)/430,(Y-cy)/330))**1.7)*.30)[...,None]*c("#ffb866"))
es=np.zeros((T.H,T.W),np.float32)
for i in range(420):
    x,y=T.rng.uniform(0,T.cw),T.rng.uniform(0,hs-120)*T.rng.uniform(.35,1); rr=.55+1.35*T.rng.random()**5; cv2.circle(es,(int(x*S*8),int(y*S*8)),max(5,int(rr*S*8)),float(T.rng.uniform(.3,1)),-1,cv2.LINE_AA,3)
K=screen(K,(T.blur(es,.75)*1.5*(1-smooth(nuv,.35,.62))*(1-smooth(Y,hs-330,hs-90)))[...,None]*c("#dbe9ff"))
# NATAL em ouro
N=T.texto("NATAL",*G["l"],peso=620,larg=78,esp=96); K=screen(K,(T.blur(N,26)*.30)[...,None]*c("#ffb24a")); K=T.letra(K,N,G["l"][2]-20,G["l"][3]+30,"#fff8e4","#f2b551",some=(1.05,1.7),luz="#fffbe9",nuvem=.05,sombra=.55,forca=.6)
# morros a direita e chao
chao=smooth(Y,hor-4,hor+8); cr_=np.interp(u.ravel(),[780,820,850,880,930,1000,1100],[846,812,794,786,777,769,762]).reshape(u.shape).astype(np.float32); mon=smooth(v-cr_,-1.2,1.6)*smooth(u,790,812)*(1-chao)
# chao: noite + luz quente
lan=[]      # lanternas nas duas margens do caminho
for a,b in (([(585,922),(530,962),(470,1004),(392,1058),(292,1118),(160,1184),(10,1258)],-1),([(668,934),(690,972),(716,1026),(746,1092),(786,1180),(836,1292),(900,1420)],1)):
    p=np.array(a,np.float32); tt=np.linspace(0,1,len(a)); 
    for q in np.linspace(0,1,10):
        x,y=np.interp(q,tt,p[:,0]),np.interp(q,tt,p[:,1]); X0,Y0=pt(x,y); h=(y-856)*.180*k
        if Y0<G["lan"] and -40<X0<T.cw+40: lan.append((X0,Y0,h))
I=np.exp(-(np.hypot((X-cx)/(300*k),(Y-pt(0,925)[1])/(78*k)))**1.6)*1.15
for x,y,h in lan: I+=np.exp(-(np.hypot((X-x)/(h*2.3),(Y-y-h*.10)/(h*.80)))**1.35)*1.15
gr=F/ (T.blur(L,45)[...,None]*.75+.25*float(L.mean())+.05); frio=(F@LU)[...,None]**.98*np.array([.20,.36,.66],np.float32)*1.0+F*np.array([.10,.14,.16],np.float32); g=frio+(gr**1.15*.25*np.array([1.65,1.0,.38],np.float32))*I[...,None]
poca=smooth(L,.46,.64)*np.maximum(smooth(v,956,966)*(1-smooth(v,1020,1028))*smooth(u,622,628)*(1-smooth(u,682,688)),smooth(v,994,998)*(1-smooth(v,1012,1017))*smooth(u,480,486)*(1-smooth(u,530,538))); g=mix(g,np.broadcast_to(c("#ffd48a"),g.shape)*(.55+.5*L)[...,None],(poca*.82)[...,None])
img=mix(K,g,chao[...,None]); mt=mix(c("#27508a"),c("#142f58"),smooth(v-cr_,0,70)[...,None])*.92+(T.blur(L-T.blur(L,12),1.0)*smooth(u,884,940)*.30)[...,None]; img=mix(img,mt,(mon*(1-A)*.92)[...,None])
# arvore iluminada
tex=(L/(T.blur(L,10)+.02)).clip(.3,2.2); lz=np.zeros((T.H,T.W,3),np.float32); hl=np.zeros_like(lz); cores=[c(h) for h in ("#ffe9b8","#ffd27a","#ffc04e","#ffe2a0","#ffb03a","#ff6b46")]; pes=[.28,.25,.18,.17,.08,.04]; pts=[]
for j,yk in enumerate(np.linspace(604,846,11)):
    q=(yk-575)/(885-575); wk=178*np.sqrt(max(0,1-((q-.60)/.64)**2)); sg=.17*wk
    for th in np.arange(-1.45,1.45,6.4/max(wk,30)): pts.append((700+wk*np.sin(th)+T.rng.normal(0,1.7),yk+sg*np.cos(th)-sg*.5+T.rng.normal(0,1.9),1.0))
for i in range(330):
    a_,r_=T.rng.uniform(0,2*np.pi),np.sqrt(T.rng.uniform(0,1)); pts.append((700+178*r_*np.cos(a_),742+158*r_*np.sin(a_),.62))
for x,y,f_ in pts:
    X0,Y0=pt(x,y); ix,iy=int(X0*S),int(Y0*S)
    if 0<=ix<T.W and 0<=iy<T.H and A[iy,ix]>.35:
        co=cores[T.rng.choice(6,p=pes)]; br=f_*T.rng.uniform(.45,1.0); r_=(1.25+1.25*T.rng.random()**2)*k**.8; cv2.circle(lz,(int(X0*S*8),int(Y0*S*8)),max(5,int(r_*S*8)),tuple(float(z) for z in (co*.35+.65)*br),-1,cv2.LINE_AA,3); cv2.circle(hl,(int(X0*S*8),int(Y0*S*8)),max(8,int(r_*2.1*S*8)),tuple(float(z) for z in co*br),-1,cv2.LINE_AA,3)
amb=T.blur(hl,8)*1.15+T.blur(hl,26)*.75; ar=F*np.array([.34,.62,.62],np.float32)*.95+tex[...,None]**1.4*amb*np.array([.66,.52,.20],np.float32); img=mix(img,ar.clip(0,1),A[...,None])
img=screen(img,T.blur(hl,3.0)*.80); img=screen(img,T.blur(hl,16)*.34); img=screen(img,T.blur(lz,.7)*1.25)
# lanternas de papel
for x,y,h in sorted(lan,key=lambda z:z[1]):
    w=h*.62; x0,x1,y0,y1=[int(z*S) for z in (x-w*1.2,x+w*1.2,y-h*1.4,y+h*.35)]; x0,y0=max(0,x0),max(0,y0); x1,y1=min(T.W,x1),min(T.H,y1)
    if x1<=x0 or y1<=y0: continue
    xs,ys=X[y0:y1,x0:x1],Y[y0:y1,x0:x1]; b=(ys-(y-h))/h; lw=w*.5*(1.0-.13*b); bd=max(.6,h*.035); al=smooth(lw-np.abs(xs-x),-bd,bd)*smooth(b,-.02,.05)*(1-smooth(b,.97,1.03)); ch=np.exp(-(np.hypot((xs-x)/(w*.40),(b-.64)/.40))**2); co=mix(c("#d9741f"),c("#ffe9b0"),(ch**.8)[...,None])*(.70+.55*ch)[...,None]; img[y0:y1,x0:x1]=mix(img[y0:y1,x0:x1],co.clip(0,1),al[...,None])
gl=np.zeros((T.H,T.W),np.float32)
for x,y,h in lan: gl+=np.exp(-np.hypot(X-x,(Y-y+h*.42)*1.05)/(h*.62))*.62
img=screen(img,(gl.clip(0,1)*.86)[...,None]*c("#ffad4a"))
# estrela no topo
sx,sy=pt(703,572); r=np.hypot(X-sx,Y-sy); R=17*k**.6; pol=np.array([[sx+(R if i%2==0 else R*.42)*np.sin(i*np.pi/5),sy-(R if i%2==0 else R*.42)*np.cos(i*np.pi/5)] for i in range(10)]); e=np.zeros((T.H,T.W),np.float32); cv2.fillPoly(e,[np.round(pol*S*16).astype(np.int32)],1.0,cv2.LINE_AA,4)
img=screen(img,(np.exp(-r/30)*.95+np.exp(-r/95)*.55+np.exp(-r/260)*.26)[...,None]*c("#ffcf7a")); img=mix(img,np.broadcast_to(c("#fffdf2"),img.shape),T.blur(e,.5)[...,None])
fl=np.exp(-np.abs(X-sx)/1.5)*np.exp(-np.abs(Y-sy)/88)+np.exp(-np.abs(Y-sy)/1.5)*np.exp(-np.abs(X-sx)/66); img=screen(img,(T.blur(fl.astype(np.float32),.7)*.95)[...,None]*c("#fff0c4")); img=screen(img,T.estrela(sx,sy,.30,"#ffe9b8",(150,80),8,.39))
# poeira dourada
po=np.zeros((T.H,T.W),np.float32)
for i in range(130):
    px,py=T.rng.normal(cx,300*k),T.rng.normal(cy+90,210*k); q=T.rng.uniform(.8,3.0)**1.2; cv2.circle(po,(int(px*S*8),int(py*S*8)),int(q*S*8),float(T.rng.uniform(.08,.5)),-1,cv2.LINE_AA,3)
img=screen(img,(T.blur(po,1.0)*.75)[...,None]*c("#ffcf80"))
if fmt=='google': img=img*(1-.34*np.exp(-(np.hypot((X-330)/470,(Y-596)/118))**2.2))[...,None]
bs=smooth(Y,G["lan"]-70,G["lan"]+110)*.66; img=mix(img,img*np.array([.34,.38,.46],np.float32)+c("#020a18")*.5,bs[...,None])
T.grava(T.acaba(img,sat=1.06,vin=.34,contr=.16,brilho=.38,nit=.20),f"nat_{fmt}")
