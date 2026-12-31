"""Produtor de costas com chapeu de palha e camisa branca (retoque de roupa sobre a foto 13463293; chapeu da foto 39146044)."""
import cv2,numpy as np
from scipy.interpolate import splprep,splev
from scipy.ndimage import distance_transform_edt as edt
LU=np.array([.299,.587,.114],np.float32); K=.6
def rd(p): return cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB).astype(np.float32)/255
def smooth(a,lo,hi): t=((a-lo)/(hi-lo)).clip(0,1); return t*t*(3-2*t)
def bl(a,s): return cv2.GaussianBlur(a,(0,0),s)
im=rd("alta/13463293.jpg"); al=np.load("homem_a.npy").astype(np.float32); H,W=al.shape
im=cv2.resize(im,None,fx=K,fy=K,interpolation=cv2.INTER_AREA); al=cv2.resize(al,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_AREA).clip(0,1); h,w=al.shape
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X,Y=xx/K,yy/K    # coordenadas da foto original
lum=im@LU; R,G,B=im[...,0],im[...,1],im[...,2]
# --- mascaras
corpo=smooth(Y,2672,2700)*al                                   # abaixo do chapeu
rg=bl(R,1.2)/np.maximum(bl(G,1.2),.02)
def elipse(cx,cy,a,b,g=0):
    m=np.zeros((h,w),np.float32); cv2.ellipse(m,(int(cx*K),int(cy*K)),(int(a*K),int(b*K)),g,0,360,1,-1,cv2.LINE_AA); return m
def poli(P,f=1.4):
    m=np.zeros((h,w),np.uint8); p=np.array(P,float)/.432+np.array([150,1900]); cv2.fillPoly(m,[np.round(p*K*16).astype(np.int32)],255,cv2.LINE_AA,4); return bl(m.astype(np.float32)/255,f)
maos=np.maximum(poli([(306,838),(330,826),(360,812),(384,804),(400,805),(405,818),(388,836),(362,853),(348,874),(332,897),(306,914),(274,916),(288,890),(302,862)]),poli([(672,830),(680,819),(700,818),(735,821),(790,824),(800,842),(828,860),(862,872),(872,876),(852,894),(806,906),(764,896),(744,874),(718,851),(692,844),(674,838)]))*al
barra=4555+70*np.sin((X-850)/1100*np.pi)                          # barra da camisa
calca=smooth(Y,barra+15,barra+45)*al
calca=np.maximum(calca,smooth(Y,4420,4470)*al*smooth(-lum,-.17,-.12)); calca=cv2.morphologyEx(calca.astype(np.float32),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31))); calca=bl(calca,.8)
pele_pesc=np.zeros((h,w),np.float32); pele_pesc[(Y<2790)&(Y>2700)&(X>1230)&(X<1640)]=1; pele_pesc*=smooth(rg,1.45,1.75)*al; pele_pesc=bl(cv2.morphologyEx(pele_pesc,cv2.MORPH_CLOSE,np.ones((7,7))),1)
cam=(al*smooth(Y,2668,2700)*(1-calca)*(1-maos)*(1-pele_pesc)).clip(0,1)
# --- camisa: o canal vermelho quase nao ve a mancha marrom; tira variacao larga (mancha), guarda dobra
L=.90*R+.10*G; L=np.where(L<.02,.02,L); wm=np.maximum(cam,1e-3)
th=cv2.morphologyEx(L,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))-L; n,lb,st,_=cv2.connectedComponentsWithStats(((th>.055)&(cam>.6)).astype(np.uint8),connectivity=8); tira=np.zeros((h,w),np.uint8)
for i in range(1,n):     # pinta de sujeira: pequena e nao alongada (costura e dobra ficam)
    x,y,ww,hh,ar=st[i]
    if 6<ar<900 and max(ww,hh)<62 and ar/(ww*hh)>.30 and max(ww,hh)/max(min(ww,hh),1)<3.4: tira[lb==i]=255
tira=cv2.dilate(tira,np.ones((5,5),np.uint8)); L=cv2.inpaint((L*255).clip(0,255).astype(np.uint8),tira,6,cv2.INPAINT_TELEA).astype(np.float32)/255*(tira>0)+L*(tira==0); L=np.maximum(L,.03); print("pintas",int((tira>0).sum()))
b1=bl(L*wm,44)/bl(wm,44); b2=bl(L*wm,8)/bl(wm,8); fina=L/b2; media=b2/b1
emb=smooth(Y,3980,4180)*.55+.18+.27*smooth(Y,4330,4430); media=media**(1-emb*.75); fina=fina**(1-emb*.35-.45*smooth(Y,4330,4430))     # barra da camisa mais lisa (sem marca de sujeira)
Ln=.80*(b1/.62)**.08*media**.80*fina**.60
# volume do corpo: relevo liso, solucao de Poisson dentro do contorno
from scipy.sparse import coo_matrix,csr_matrix; from scipy.sparse.linalg import spsolve
f=6; ms=cv2.resize(al,(w//f,h//f),interpolation=cv2.INTER_AREA)>.5; idx=-np.ones(ms.shape,int); idx[ms]=np.arange(ms.sum()); N=int(ms.sum()); ii,jj=np.nonzero(ms); k0=idx[ii,jj]; rowp=[k0]; colp=[k0]; val=[np.full(N,4.0)]
for dy,dx in ((0,1),(0,-1),(1,0),(-1,0)):
    a_,b_=np.clip(ii+dy,0,ms.shape[0]-1),np.clip(jj+dx,0,ms.shape[1]-1); q=idx[a_,b_]; o=q>=0; rowp.append(k0[o]); colp.append(q[o]); val.append(np.full(o.sum(),-1.0))
u=spsolve(csr_matrix((np.concatenate(val),(np.concatenate(rowp),np.concatenate(colp))),shape=(N,N)),np.ones(N)); U=np.zeros(ms.shape,np.float32); U[ms]=np.sqrt(np.maximum(2*u,0)); U=bl(U,1.6)*f; hgt=cv2.resize(U,(w,h),interpolation=cv2.INTER_CUBIC); hgt=bl(hgt,7)
nx=cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=3)/8; ny=cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=3)/8; nz=1/np.sqrt(1+nx*nx+ny*ny); nx,ny=-nx*nz,-ny*nz
luz=.93+.30*smooth(nx,.05,.95)-.26*smooth(-nx,.10,.95)-.08*smooth(ny,.2,.9)+.10*smooth(-ny,.2,.9)
Ln=(Ln*luz).clip(0,1.15)
t=smooth(Ln,.30,.95)[...,None]; frio,quente=np.array([.66,.73,.86],np.float32),np.array([1.0,.975,.93],np.float32); cor=frio*(1-t)+quente*t
camisa=Ln[...,None]*cor
# costura e botoes continuam: detalhe fino original
out=im.copy(); out=out*(1-cam[...,None])+camisa*cam[...,None]
# --- calca jeans escura
lc=(bl(lum,.8)*1.5+.035)*(.9+.35*smooth(nx,.1,.9)-.2*smooth(-nx,.2,.9)); jeans=lc[...,None]*np.array([.62,.82,1.18],np.float32); out=out*(1-calca[...,None])+jeans*calca[...,None]
# --- pele um pouco mais natural
sk=np.maximum(maos,pele_pesc)[...,None]; out=out*(1-sk)+((im**.92)*np.array([1.0,.98,.95],np.float32))*sk
# --- apaga o chapeu velho; cabeca em sombra embaixo da aba
A=al*smooth(Y,2600,2640); orelhas=al*np.where(((X<1252)|(X>1568))&(Y>2598)&(Y<2712),1,0).astype(np.float32); orelhas=bl(orelhas,1.0)
cab=elipse(1408,2560,212,215); ore=bl(elipse(1626,2626,40,70,8),1.2); A=np.maximum(np.maximum(np.maximum(al*smooth(Y,2668,2690),orelhas*(X<1400)),cab),ore)
hc=np.array([.13,.095,.075],np.float32)*(1+.25*np.random.default_rng(3).normal(0,1,(h,w,1)).astype(np.float32)*.25); mk=(cab*(1-np.maximum(orelhas,pele_pesc))*(1-smooth(Y,2700,2716)))[...,None]; out=out*(1-mk)+hc*mk; mi=bl(elipse(1612,2632,18,44,8),4); so_=np.array([.60,.33,.23],np.float32)*(1-.45*mi[...,None])*(1-.25*smooth(-X,-1626,-1590))[...,None]; out=out*(1-ore[...,None])+so_*ore[...,None]
# --- chapeu de palha
cr=rd("alta/39146044.jpg"); P=[(74,525),(80,500),(120,470),(200,430),(260,402),(330,382),(402,367),(410,330),(430,280),(445,235),(465,172),(482,142),(520,113),(560,93),(640,71),(720,59),(800,56),(850,63),(880,79),(920,115),(960,151),(1000,191),(1040,241),(1080,297),(1105,347),(1160,359),(1204,375),(1260,406),(1320,446),(1380,502),(1419,560),(1439,610),(1449,670),(1447,720),(1437,770),(1409,830),(1369,879),(1320,919),(1270,953),(1200,988),(1120,1013),(1040,1027),(960,1030),(880,1027),(800,1014),(740,997),(680,974),(620,952),(560,932),(500,902),(440,866),(400,842),(350,804),(300,768),(240,722),(190,676),(150,636),(115,596),(86,560)]
p=np.array(P,float)/.8+np.array([1680,100]); q=np.r_[p,p[:1]]; m=np.zeros(cr.shape[:2],np.uint8); cv2.fillPoly(m,[np.round(q*8).astype(np.int32)],255,cv2.LINE_AA,3); m=cv2.erode(m,np.ones((5,5),np.uint8)); m=bl(m.astype(np.float32)/255,1.6)
gr=np.zeros(cr.shape[:2],np.uint8); gr[950:990,2140:2260]=255; y0,y1,x0,x1=900,1040,2090,2310; cr[y0:y1,x0:x1]=cv2.inpaint((cr[y0:y1,x0:x1]*255).astype(np.uint8),gr[y0:y1,x0:x1],7,cv2.INPAINT_TELEA).astype(np.float32)/255
furo=smooth(cr[...,1]-cr[...,2],.42,.62)*smooth(cr@LU,.42,.55)*np.where(np.arange(cr.shape[1])[None]>2960,1,0)*np.where(np.arange(cr.shape[0])[:,None]<1150,1,0)     # furos da trama: deixam ver o ceu
esc=.565*K; ang=9.5; cx,cy=2632,900; M=cv2.getRotationMatrix2D((cx,cy),ang,esc); alvo=(1408*K,2424*K); M[0,2]+=alvo[0]-cx; M[1,2]+=alvo[1]-cy
F=np.array([[-1,0,2*alvo[0]],[0,1,0],[0,0,1]],float); M=(F@np.vstack([M,[0,0,1]]))[:2]                            # espelha: o lado iluminado fica do lado do sol
hs=cv2.warpAffine(bl(np.dstack([cr*m[...,None],m,m*furo]),1.0),M,(w,h),flags=cv2.INTER_AREA); hp,hm,hf=hs[...,:3],hs[...,3],hs[...,4]
hc3=hp/np.maximum(hm,.02)[...,None]; ho=(hc3@LU)[...,None]; hc3=(ho+(hc3-ho)*.86)*np.array([1.0,.98,1.0],np.float32)
# sombra do chapeu sobre pescoco e gola
sm=bl(np.roll(hm,int(42*K),0),16*K)*(1-hm)*smooth(-Y,-2860,-2700); out=out*(1-.62*sm[...,None])
out=out*(1-hm[...,None])+hc3*hm[...,None]; A=np.maximum(A*(1-hm),0)+hm; A=(A-hf*.55).clip(0,1)
np.savez_compressed("homem2.npz",rgb=(out.clip(0,1)*65535).astype(np.uint16),a=(A*255).astype(np.uint8),hat=(hm*255).astype(np.uint8))
fundo=np.array([.55,.68,.50],np.float32); v=out*A[...,None]+fundo*(1-A[...,None]); v=v[int(1900*K):int(5300*K),int(150*K):int(2650*K)]; v=cv2.resize(v,None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA)
cv2.imwrite("/tmp/h2.jpg",cv2.cvtColor((v.clip(0,1)*255).astype(np.uint8),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,92]); print(v.shape)
