"""Cena de Ano Novo 2027: produtor de costas diante da lavoura, 2027 nascendo no horizonte.
uso: cena.py feed|story|google [S]   (S = pixels por px de CSS). Fotos: Pexels 13463293 (produtor), 13463274 e 13463300 (ceu), 33786759 (folhas)"""
import sys,cv2,numpy as np
from PIL import Image,ImageFont,ImageDraw
Image.MAX_IMAGE_PIXELS=None
fmt=sys.argv[1]; S=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
G={"feed":dict(W=1080,H=1350,ph=1420,ox=-62,top=-168,sol=(776,624),num=(44,1040,58,700),fol=[(960,1392,300,42,True,8,.62,(1.35,1.05,.55)),(150,1190,430,42,False,10,.80,(1.40,1.06,.55))]),
   "story":dict(W=1080,H=1920,ph=1480,ox=-74,top=94,sol=(782,922),num=(44,1040,300,1000),fol=[(900,1800,420,42,True,10,.62,(1.35,1.05,.55)),(170,1600,560,42,False,13,.80,(1.40,1.06,.55))]),
   "google":dict(W=1200,H=900,ph=1200,ox=-40,top=-322,sol=(934,346),num=(430,1156,134,436),fol=[(130,900,360,42,False,9,.78,(1.40,1.06,.55)),(1130,950,240,42,True,8,.60,(1.35,1.05,.55))])}[fmt]
W,H=int(G["W"]*S),int(G["H"]*S); rng=np.random.default_rng(27)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X,Y=xx/S,yy/S; LU=np.array([.299,.587,.114],np.float32)
def blur(a,s): return cv2.GaussianBlur(a,(0,0),max(s*S,.3))
def rs(a,w,h): return cv2.resize(a,(int(round(w)),int(round(h))),interpolation=cv2.INTER_AREA if a.shape[1]>w else cv2.INTER_CUBIC).clip(0,1)
def smooth(a,lo,hi): t=((a-lo)/(hi-lo)).clip(0,1); return t*t*(3-2*t)
def screen(a,b): return 1-(1-a)*(1-np.clip(b,0,1))
def c(h): h=h.lstrip("#"); return np.array([int(h[i:i+2],16) for i in (0,2,4)],np.float32)/255
def rd(p): return cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB).astype(np.float32)/255
# ---------- foto do produtor + mascaras
ft=rd("alta/13463293.jpg"); fur=np.zeros(ft.shape[:2],np.uint8)
for x,y,a,b,g in [(1246,2292,36,27,20),(1317,2283,37,10,6),(1525,2232,15,19,0)]: cv2.ellipse(fur,(x,y),(a,b),g,0,360,255,-1)
q=(slice(2180,2360),slice(1160,1600)); ft[q]=cv2.inpaint((ft[q]*255).astype(np.uint8),fur[q],14,cv2.INPAINT_TELEA).astype(np.float32)/255
al=cv2.resize(cv2.imread("homem.webp",0),(ft.shape[1],ft.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255; ph=G["ph"]*S; k=ph/ft.shape[0]; pw=ft.shape[1]*k
ft=rs(ft,pw,ph); al=rs(al,pw,ph); ph,pw=al.shape
lum=ft@LU; fy=np.linspace(0,1,ph,dtype=np.float32)[:,None]*np.ones((1,pw),np.float32); ex=ft[...,2]-ft[...,0]
lim=smooth(lum,.50,.64)*smooth(ex,-.12,.00)                    # ceu claro ou azulado; o pendao do milho e alaranjado
ceu=(1-smooth(fy,.560,.590)).astype(np.float32)
ceu=blur(ceu*(1-al),.8).clip(0,1)
def tela(a,val=0):
    o=np.full((H,W)+a.shape[2:],val,np.float32); x0,y0=int(G["ox"]*S),int(G["top"]*S)
    sx0,sy0=max(0,-x0),max(0,-y0); dx0,dy0=max(0,x0),max(0,y0); w=min(W-dx0,pw-sx0); h=min(H-dy0,ph-sy0)
    o[dy0:dy0+h,dx0:dx0+w]=a[sy0:sy0+h,sx0:sx0+w]; return o,dx0+w,dy0+h
F,xe,ye=tela(ft); A,_,_=tela(al); C,_,_=tela(ceu,1.0)
y0=int(G["top"]*S); sy0=max(0,-y0); dy0=max(0,y0); h=ye-dy0; hy=int(.585*ph); n=0
trechos=[(.672,.915,True,1.22),(.690,.985,False,1.12),(.675,.940,True,1.05),(.680,.900,False,1.30)]
while xe<W:   # estende a lavoura com outros trechos do mesmo milho, emendados pelo caminho de menor erro
    u0,u1,esp,z=trechos[n%4]; n+=1; ov=int(80*S); pat=np.dstack([ft,ceu])[:,int(u0*pw):int(u1*pw)]; pat=pat[:,::-1] if esp else pat
    pat=cv2.resize(pat,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC).clip(0,1); pat=pat[int(hy*z)-hy:]; pat=np.vstack([pat,pat[-1:].repeat(max(0,ph-pat.shape[0]),0)])[sy0:sy0+h]
    fal=min(W-xe,pat.shape[1]-ov); tira,tc=pat[...,:3],pat[...,3]; base=F[dy0:ye,xe-ov:xe].copy(); cb=C[dy0:ye,xe-ov:xe].copy(); e=((base-tira[:,:ov])**2).sum(2); M=e.copy()
    for i in range(1,h):
        a=M[i-1]; M[i]+=np.minimum(np.minimum(np.r_[1e9,a[:-1]],a),np.r_[a[1:],1e9])
    j=int(M[-1].argmin()); cam=np.zeros(h,int); cam[-1]=j
    for i in range(h-2,-1,-1):
        a,b=max(0,j-1),min(ov,j+2); j=a+int(M[i,a:b].argmin()); cam[i]=j
    m=smooth(np.arange(ov)[None]-cam[:,None],-3*S,3*S).astype(np.float32)
    F[dy0:ye,xe-ov:xe]=base*(1-m[...,None])+tira[:,:ov]*m[...,None]; F[dy0:ye,xe:xe+fal]=tira[:,ov:ov+fal]
    C[dy0:ye,xe-ov:xe]=cb*(1-m)+tc[:,:ov]*m; C[dy0:ye,xe:xe+fal]=tc[:,ov:ov+fal]; xe+=fal
if ye<H:
    F[ye:]=F[2*ye-H:ye][::-1] if 2*ye-H>0 else F[ye-1:ye]; A[ye:]=A[ye-1:ye]; C[ye:]=0
sx,sy=G["sol"]; hor=G["top"]+.585*G["ph"]; r=np.hypot(X-sx,Y-sy)
# ---------- ceu de amanhecer: nuvens altas de uma foto, nuvens baixas e brilho de outra, mesma cor
def poe(cg,solx,soly,esc):
    cg=rs(cg,cg.shape[1]*esc,cg.shape[0]*esc); ox,oy=sx*S-solx*cg.shape[1],hor*S-soly*cg.shape[0]; w,h=cg.shape[1]-1,cg.shape[0]-1
    Mx=xx-ox; Mx=np.abs(Mx); Mx=np.where(Mx>w,2*w-Mx,Mx); My=np.abs(yy-oy).clip(0,h)
    return cv2.remap(cg,Mx.astype(np.float32),My.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def sem_passaro(im,cx):   # apaga aves e pontos escuros do ceu
    for x,y,w,h in cx:
        x0,y0,x1,y1=max(0,int(x-w)),max(0,int(y-h)),min(im.shape[1],int(x+w)),min(im.shape[0],int(y+h)); m=np.zeros((y1-y0,x1-x0),np.uint8)
        m[int(y-h*.62)-y0:int(y+h*.62)-y0,max(0,int(x-w*.62)-x0):int(x+w*.62)-x0]=255
        im[y0:y1,x0:x1]=cv2.inpaint((im[y0:y1,x0:x1]*255).astype(np.uint8),m,9,cv2.INPAINT_TELEA).astype(np.float32)/255
    return im
ca=rd("alta/13463274.jpg"); ca=sem_passaro(ca,[(1858,1410,60,95),(735,1845,95,65),(1165,2090,45,40),(1460,2050,45,32),(780,415,40,40)])[:2130]
ea=max(W/ca.shape[1],(hor*S*.80)/ca.shape[0])*1.02; KA=poe(ca,(sx*S-(W-ca.shape[1]*ea+2))/(ca.shape[1]*ea),.99,ea)
mda=cv2.medianBlur((KA*255).astype(np.uint8),2*int(9*S)+1).astype(np.float32)/255; KA=np.maximum(KA,mda-.055)   # pontos escuros isolados
cb=sem_passaro(rd("alta/13463300.jpg"),[(2955,2392,95,80)])[:2765][:,::-1]; KB=poe(cb,.72,.985,W/cb.shape[1]*(1.12 if fmt=="google" else 1.02))
md=cv2.medianBlur((KB*255).astype(np.uint8),2*int(13*S)+1).astype(np.float32)/255; lim_=np.minimum(KB,md+.035); wz=(smooth(-Y,-(hor-95),-(hor-125)))[...,None]; KB=KB*(1-wz)+lim_*wz
def grada(K,p,det):
    L=K@LU; t=smooth(Y,hor-min(690,hor+15),hor+10)[...,None]; top,mid,low=c("#1677b0"),c("#a4d6df"),c("#ffd27c")
    g=np.where(t<.55,top+(mid-top)*(t/.55),mid+(low-mid)*((t-.55)/.45)); d=(L-blur(L,70))[...,None]
    return (K**.82*1.06)*p+(g*(.80+.40*smooth(L,.15,.85))[...,None]+d*np.array([1.25,1.12,.95],np.float32)*det)*(1-p)
mb=smooth(Y,hor-250,hor-110)[...,None]; K=grada(KA,.50,1.6)*(1-mb)+grada(KB,.50,1.35)*mb
qh=np.exp(-(np.hypot((X-sx)/520,(Y-hor+10)/150))**2)[...,None]; K=K.clip(0,1)*(1-.34*qh)+K.clip(0,1)*c("#ffb45a")*.34*qh+c("#ff9d3c")*.10*qh   # horizonte mais quente perto do sol
sol=np.exp(-(r/34)**2)[...,None]*c("#fffef6")*1.1+np.exp(-r/70)[...,None]*c("#fff0c4")*.75+np.exp(-r/150)[...,None]*c("#ffd57e")*.55+np.exp(-r/360)[...,None]*c("#ffac45")*.42
K=screen(K.clip(0,1),sol); Ks=K.copy()
# ---------- numero
def numero():
    x0,x1,y0,y1=[v*S for v in G["num"]]; f=ImageFont.truetype("fontes/NotoSerifDisplay.ttf",1400); f.set_variation_by_axes([480,64]); g=[]
    for ch in "2027":
        b=f.getbbox(ch); m=Image.new("L",(b[2]-b[0]+20,b[3]-b[1]+20),0); ImageDraw.Draw(m).text((10-b[0],10-b[1]),ch,font=f,fill=255); g.append(np.asarray(m.crop(m.getbbox()),np.float32)/255)
    gap=64; tot=sum(a.shape[1] for a in g)+gap*3; alt=max(a.shape[0] for a in g); o=np.zeros((alt,tot),np.float32); x=0
    for a in g: o[(alt-a.shape[0])//2:(alt-a.shape[0])//2+a.shape[0],x:x+a.shape[1]]=a; x+=a.shape[1]+gap
    o=cv2.resize(o,(int(x1-x0),int(y1-y0)),interpolation=cv2.INTER_AREA); N=np.zeros((H,W),np.float32); N[int(y0):int(y0)+o.shape[0],int(x0):int(x0)+o.shape[1]]=o; return N
N=numero(); nt=smooth(Y,G["num"][2],G["num"][3]); cn=c("#07412f")+(c("#23915a")-c("#07412f"))*nt[...,None]
cn=cn*(1+.35*np.exp(-r/420)[...,None]); nuv=smooth((Ks@LU)-blur(Ks@LU,40),.02,.22)          # nuvem clara passa um pouco na frente do numero
an=N*(1-smooth(nt,.40,.92))*(1-.55*np.exp(-(r/200)**2))*(1-.38*nuv)
Nb=blur(N,1.2); lz=np.clip(Nb-np.roll(np.roll(Nb,int(-3*S),1),int(-3*S),0),0,1)*N; sb=np.clip(blur(np.roll(np.roll(N,int(6*S),0),int(-5*S),1),9)-N,0,1)*.20*(1-nt)
K=K*(1-sb[...,None]); K=K*(1-an[...,None])+cn*an[...,None]; K=screen(K,(lz*.75*(1-smooth(nt,.34,.86)))[...,None]*c("#ffe3a3"))
# ---------- lavoura
F2=(F**1.15)*(.92-.62*smooth(Y,hor+40,hor+560))[...,None]*np.array([1.02,1.0,.84],np.float32)
qt=np.exp(-(np.hypot((X-sx)/430,(Y-hor-18)/150))**2); pend=smooth(F[...,0]-F[...,2],.02,.28)
F2=F2*(1+qt[...,None]*np.array([.62,.40,.06],np.float32)*(.30+.60*pend[...,None])); F2=screen(F2.clip(0,1),(qt*.13)[...,None]*c("#ffb84d"))
img=K*C[...,None]+F2*(1-C[...,None])
fyt=(Y-G["top"])/G["ph"]; lin=np.clip(((np.arange(H)/S-G["top"])/G["ph"]),0,.574); base=F.copy(); base[A>.02]=np.nan
rl=np.nan_to_num(np.nanpercentile(base[:,:min(xe,W)],62,axis=1),nan=.9).astype(np.float32); il=np.clip(((lin*G["ph"]+G["top"])*S).astype(int),0,H-1); rl=cv2.GaussianBlur(rl[il][:,None],(1,0),1) if False else rl[il]
raz=np.clip(blur(F,.6)/np.maximum(rl[:,None],.2),0,1.0); rg=(raz@LU)[...,None]; raz=np.where(raz[...,2:]>=raz[...,:1],np.minimum(rg*1.06,1),raz); mult=K*raz; fb=1-smooth((Y-G["top"])/G["ph"],.590,.632)
img=img*(1-fb[...,None])+mult*fb[...,None]; dentro=(1-smooth((Y-G["top"])/G["ph"],.555,.575))[...,None]; img=img*(1-dentro)+K*dentro
nv=np.exp(-((Y-hor-4)/44)**2)*(.30+.45*np.exp(-(np.abs(X-sx)/330)**2))*.55; img=img*(1-nv[...,None])+nv[...,None]*c("#ffe0a0")
# ---------- homem em contraluz
lh=(F@LU)[...,None]; fyt=(Y-G["top"])/G["ph"]; cam=A*smooth(fyt,.485,.505)*(1-smooth(fyt,.815,.835))*smooth(-(F[...,0]-F[...,1]),-.30,-.20)
cr=F/np.maximum(lh,.05); mc=(cr*(cam*(lh[...,0]>.35))[...,None]).sum((0,1))/max((cam*(lh[...,0]>.35)).sum(),1); F=F*(1-.62*cam[...,None])+(lh*mc)*.62*cam[...,None]
bx=blur(lh[...,0],26); lh2=lh*(1+(np.clip(.60/np.maximum(bx,.25),.8,1.35)-1)[...,None]*.45*cam[...,None]); F=F*(lh2/np.maximum(lh,.02)); lh=(F@LU)[...,None]; ho=lh+(F-lh)*.74; ho=(ho**1.55)*np.array([.60,.485,.385],np.float32)*(1-.55*smooth(Y,hor+140,hor+460))[...,None]
lado=np.clip(blur(A,1)-np.roll(blur(A,1),int(-6*S),1),0,1); topo=np.clip(blur(A,1)-np.roll(blur(A,1),int(5*S),0),0,1)
rim=A*blur(lado*.62+topo*.42,1.0)*(.14+.95*np.exp(-(np.hypot(X-sx,(Y-hor)*1.25)/430)**2))*(1-smooth(Y,hor+60,hor+230))
ho=screen(ho.clip(0,1),(rim*1.15).clip(0,1)[...,None]*c("#ffd07c"))
ho=screen(ho,blur(img*(1-A[...,None]),14)*A[...,None]*.40*(1-.8*smooth(Y,hor+60,hor+300))[...,None])
img=img*(1-A[...,None])+ho*A[...,None]
# ---------- raios de luz
ang=np.arctan2(Y-sy,X-sx); na=720; b=rng.random(na).astype(np.float32); b=cv2.GaussianBlur(np.r_[b,b,b][None],(0,0),3.2)[0][na:2*na]; b=((b-b.min())/(b.max()-b.min()))**2.2
ri=np.interp(((ang+np.pi)/(2*np.pi)*na).ravel(),np.arange(na),b).reshape(H,W).astype(np.float32)*np.exp(-r/430)*smooth(r,20,150)
img=screen(img,(blur(ri,2)*.28)[...,None]*c("#ffd892")); img=screen(img,(np.exp(-r/240)*.20)[...,None]*c("#ffcc7a"))
est=np.zeros((H,W),np.float32)
for i in range(12):
    t=i*np.pi/6+.13; d=np.abs(-(X-sx)*np.sin(t)+(Y-sy)*np.cos(t)); l=(X-sx)*np.cos(t)+(Y-sy)*np.sin(t); comp=150 if i%2 else 92
    est+=np.where(l>0,np.exp(-(d/(1.1+l*.012))**2)*np.exp(-l/(comp*.42)),0)
img=screen(img,(blur(est,.8)*.55*(1-.75*A))[...,None]*c("#fff1cf"))
# ---------- escurece a base para o texto
bs=smooth(Y,hor+90,hor+470)*.62; img=img*(1-bs[...,None])+c("#04170d")*bs[...,None]
# ---------- folhas desfocadas em primeiro plano
fo=rd("alta/33786759.jpg"); lf=fo@LU; az=fo[...,2]-fo[...,1]; af=1-smooth(lf,.44,.60); af[:,:800]=1; af[:,3150:]=0
fo=np.dstack([fo*af[...,None],af])
def folha(cx,cy,larg,giro,esp,bl,esc,cor):   # (cx,cy) = onde cai, na tela, o meio da borda de folhas; larg = px de CSS por 1000 px da foto
    global img
    e=larg*S/1000; R=cv2.getRotationMatrix2D((2560,1500),giro,e)   # (2560,1500): meio da borda das folhas na foto
    R[0,2]+=cx*S-2560; R[1,2]+=cy*S-1500
    if esp: R=np.array([[-1,0,2*cx*S],[0,1,0],[0,0,1]],float)@np.vstack([R,[0,0,1]]); R=R[:2]
    q=cv2.warpAffine(fo,R.astype(np.float64),(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)); q=cv2.GaussianBlur(q,(0,0),bl*S)
    pre,aa=q[...,:3],q[...,3:].clip(0,1); g=(pre@LU)[...,None]; img=img*(1-aa)+((g+(pre-g)*.95)*np.array(cor,np.float32)*esc).clip(0,1)
for f in G["fol"]: folha(*f)
# ---------- poeira de luz, vinheta e grao
P=np.zeros((H,W),np.float32)
for _ in range(46):
    px,py=rng.normal(sx+10,190),rng.normal(hor+10,95); R=rng.uniform(1.2,4.2) if rng.random()<.85 else rng.uniform(6,12)
    if 0<px<G["W"] and 0<py<G["H"]: cv2.circle(P,(int(px*S),int(py*S)),max(1,int(R*S)),float(rng.uniform(.25,.8)*(1 if R<5 else .28)),-1,cv2.LINE_AA)
img=screen(img,(blur(P,1.6)*(1-A)*.62)[...,None]*c("#ffe4a6"))
vg=1-.22*smooth(np.hypot((X-G["W"]/2)/G["W"],(Y-G["H"]*.46)/G["H"]),.42,.80); img=img*vg[...,None]
img=img+rng.normal(0,.010,(H,W,1)).astype(np.float32); img=img.clip(0,1)
cv2.imwrite(f"arte/cena_{fmt}.png",cv2.cvtColor((img*255+.5).astype(np.uint8),cv2.COLOR_RGB2BGR)); print(fmt,img.shape,xe,ye,round(hor))
