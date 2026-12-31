"""Compoe os quadros do video de Ano Novo a partir das camadas.
uso: python3 video/quadros.py foto t1 t2 ...        grava video/teste/q_<t>.jpg
     python3 video/quadros.py filme ini fim saida.mp4   (numeros de quadro, 30 por segundo)"""
import sys,subprocess,os,cv2,numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")); os.makedirs("video/teste",exist_ok=True)
cv2.setNumThreads(1); FPS=30; DUR=9.0; W,H=1080,1920; hor=968.; sx=756.; S=1.25; LU=np.array([.299,.587,.114],np.float32)
def c(h): h=h.lstrip("#"); return np.array([int(h[i:i+2],16) for i in (0,2,4)],np.float32)/255
def smooth(a,lo,hi): t=np.clip((a-lo)/(hi-lo),0,1); return t*t*(3-2*t)
def fora(t,a,b,n=3): x=min(max((t-a)/(b-a),0),1); return 1-(1-x)**n            # sai rapido e pousa devagar
def suave(t,a,b): x=min(max((t-a)/(b-a),0),1); return x*x*(3-2*x)
L={n:np.load(f"video/camadas/{n}.npy") for n in ["ceu","numero","lav1","lav0","homem1","homem0","sombra","folhas"]}; T=np.load("video/texto.npz"); T={k:T[k] for k in T.files}
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); YH,XH=np.mgrid[0:H//2,0:W//2].astype(np.float32)*2+.5       # mapas de luz em meia resolucao
rng=np.random.default_rng(27); LC=int(hor+24)                                                          # linhas do ceu
# ---- raios: ruido angular fino, dois desenhos que se cruzam
NA=7200
def ruido(sem,sig):
    q=np.random.default_rng(sem).random(720).astype(np.float32); q=cv2.GaussianBlur(np.r_[q,q,q][None],(0,0),sig)[0][720:1440]; q=((q-q.min())/(q.max()-q.min()))**1.8; return np.interp(np.arange(NA)/10,np.arange(721),np.r_[q,q[:1]]).astype(np.float32)
R1,R2=ruido(5,5.5),ruido(11,6.5)
# ---- mapas fixos
nt=smooth(yy[:LC],392,986); FN=(1-smooth(nt,.46,.97)); CN0=c("#053f2c"); CN1=c("#1f9a57"); cn=CN0*(1-smooth(nt,.05,.75)[...,None])+CN1*smooth(nt,.05,.75)[...,None]; FL=.95*(1-smooth(nt,.42,.92)); FS=.22*(1-nt)
prof=smooth(yy,hor,hor+330); NV1=(np.exp(-((yy-hor-2)/26)**2)*(.35+.55*np.exp(-(np.abs(xx-sx)/300)**2))*.72)[...,None]; NV2=(np.exp(-((yy-hor-34)/70)**2)*np.exp(-(np.abs(xx-sx)/420)**2)*.30)[...,None]
bs=(smooth(yy,hor+70,hor+470)*.50+.16*smooth(xx,470,640)*smooth(yy,hor+40,hor+150)*(1-smooth(yy,hor+560,hor+700)))[...,None]
VG=(1-.26*smooth(np.hypot((xx-W/2)/W,(yy-H*.46)/H),.42,.80))[...,None]; GR=rng.normal(0,.0038,(H+64,W+64,1)).astype(np.float32)
PT=[dict(x=rng.normal(sx-30,300),y=hor+rng.uniform(-150,560),r=rng.uniform(1.0,2.9) if rng.random()<.84 else rng.uniform(5,11),v=rng.uniform(9,30),d=rng.uniform(-6,14),f=rng.uniform(.15,.5),p=rng.uniform(0,6.28),b=rng.uniform(.30,.95)) for _ in range(170)]
AV=[(0,0,1.0),(-46,20,.92),(-88,46,.86),(40,30,.90),(84,58,.84),(128,82,.80),(-140,78,.78),(176,118,.74),(-30,92,.70)]      # bando em V
def warp(a,sc,cx,cy,dx=0,dy=0,ox=0,oy=0,w=W,h=H,rot=0.,val=0):
    """a: camada em S px por unidade, canto (ox,oy). escala sc em torno de (cx,cy), depois desloca (dx,dy)."""
    co,si=np.cos(np.radians(rot))*sc/S,np.sin(np.radians(rot))*sc/S; bx,by=(ox-cx)*sc,(oy-cy)*sc; cr,sr=np.cos(np.radians(rot)),np.sin(np.radians(rot))
    M=np.array([[co,-si,cx+dx+cr*bx-sr*by],[si,co,cy+dy+sr*bx+cr*by]],np.float32); return cv2.warpAffine(a,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE if val is None else cv2.BORDER_CONSTANT,borderValue=0)
def sobe(a): return cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)
def scr(a,b): np.subtract(1,b,out=b); np.subtract(1,a,out=a); a*=b; np.subtract(1,a,out=a); return a
def quadro(i):
    t=i/FPS
    luz=.40+.60*suave(t,-.35,2.3); luz*=1+.018*np.sin(2*np.pi*t*.31)            # o sol nasce
    sy=hor+30-54*fora(t,-.1,2.5,2); cam=1-fora(t,-.3,4.6,3); cam=max(cam,0)       # camera: perto -> longe
    # luz em meia resolucao
    dxh,dyh=XH-sx,YH-sy; r=np.sqrt(dxh*dxh+dyh*dyh); an=((np.arctan2(dyh,dxh)+np.pi)/(2*np.pi)*NA)
    k=.5+.5*np.sin(2*np.pi*t/7.5); raio=(np.roll(R1,int(t*26))*(.35+.65*k)+np.roll(R2,int(-t*19))*(1-.65*k))[np.clip(an,0,NA-1).astype(np.int32)]
    e=smooth(r,24,170); rb=raio*e; ray1=np.exp(-r/520)*rb*.34*luz**1.4; ray2=np.exp(-r/360)*rb*.17*luz**1.4; g2=np.exp(-r/210)*.20*luz
    sol=(np.exp(-(r/30)**2)[...,None]*c("#fffef6")*1.2+np.exp(-r/62)[...,None]*c("#fff2c8")*.85)*min(1,luz*1.15)+np.exp(-r/140)[...,None]*c("#ffd070")*.62*luz+np.exp(-r/380)[...,None]*c("#ff9f38")*.46*(.45+.55*luz)
    # ceu
    q=warp(L["ceu"],1.0+.058*t/DUR,sx,hor,h=LC,val=None); K=q[...,:3]; nuv=q[...,3]; m=1-luz
    if m>.01: lk=(K@LU)[...,None]; K=(K*(1-.35*m)+lk*.35*m)*(1-m*np.array([.60,.50,.36],np.float32)*(1-.35*smooth(yy[:LC],480,960)[...,None]))
    hl=LC//2+1; K=scr(K,np.clip(cv2.resize(ray1[:hl],(W,hl*2))[:LC,:,None]*c("#ffdf9c"),0,1)); K=scr(K,np.clip(cv2.resize(sol[:hl],(W,hl*2))[:LC],0,1))
    # aves
    if True:
        bx,by=1010-46*t,742-9*t; ax0,ay0,aw,ah,q4=int(bx)-190,int(by)-60,440,210,4; cv8=np.zeros((ah*q4,aw*q4),np.uint8)
        for j,(ax,ay,z) in enumerate(AV):          # asas cheias, afinando ate a ponta; batem e planam
            px,py=bx+ax*1.15+5*np.sin(t*.7+j)-ax0,by+ay*.62+4*np.sin(t*.9+j*1.7)-ay0; w=14.5*z; pl=.30+.70*smooth(np.sin(2*np.pi*(t*.23+j*.37)),-.35,.35); fl=np.sin(2*np.pi*(t*(2.3+.13*(j%4))+j*.31))*pl-.12; u=np.linspace(0,1,15); a=8.0*z*fl
            for sg in (-1,1):
                X_=px+sg*w*u; Y_=py-a*np.sin(u*np.pi*.62)*1.05+3.6*z*u*u; e_=1.9*z*(1-u)**.75+.28; pts=np.r_[np.c_[X_,Y_-e_*.45],np.c_[X_,Y_+e_*.55][::-1]]; cv2.fillPoly(cv8,[np.int32(pts*q4*16)],255,cv2.LINE_AA,4)
            cv2.ellipse(cv8,((float(px-.8*z)*q4,float(py+.4*z)*q4),(7.2*z*q4,2.7*z*q4),-4.),255,-1,cv2.LINE_AA)
        cm=cv2.resize(cv8,(aw,ah),interpolation=cv2.INTER_AREA).astype(np.float32)/255; cv=np.zeros((LC,W),np.float32); l0,l1,k0,k1=max(0,ax0),min(W,ax0+aw),max(0,ay0),min(LC,ay0+ah); cv[k0:k1,l0:l1]=cm[k0-ay0:k1-ay0,l0-ax0:l1-ax0]
        y0,y1=max(0,int(by-60)),min(LC,int(by+150)); b=cv[y0:y1][...,None]*.72; K[y0:y1]=K[y0:y1]*(1-b)+c("#17343f")*b
    # numero: nasce atras da lavoura
    su=1-fora(t,-.15,2.1,3); sn=1+.05*cam; dn=92*su       # titulo ja esta na tela no primeiro quadro e sobe com o sol
    if True:
        q=warp(L["numero"],sn,sx,hor,dy=dn,h=LC); rl=np.hypot(xx[:LC]-sx,yy[:LC]-sy); a=q[...,0]*FN*(1-.5*np.exp(-(rl/170)**2))*(1-.30*nuv); vv=.55+.45*luz; cc=cn*(1+.5*np.exp(-rl/360)[...,None])*vv
        K*=(1-q[...,2]*FS)[...,None]; a=a[...,None]; K=K*(1-a)+cc*a; K=scr(K,np.clip((q[...,1]*FL*(.75+.65*suave(t,.4,2.2)*(1+.9*np.exp(-((t-2.2)/.42)**2))))[...,None]*c("#ffe3a3"),0,1))
    img=np.zeros((H,W,3),np.float32); img[:LC]=K
    # lavoura com vento leve
    y0=int(hor-14); sc=1+.085*cam; Y_=yy[y0:]; X_=xx[y0:]; p=prof[y0:]; u=(X_-sx)/(Y_-hor+60); raj=.55+.45*np.sin(2*np.pi*(X_/760-t*.21)+u*.6)
    ond=p**1.6*raj; mx=((sx+(X_-sx)/sc+ond*(1.5*np.sin(2*np.pi*(X_/92+Y_/120-t*.62))))*S); my=((hor+(Y_-hor)/sc+ond*(.9*np.sin(2*np.pi*(X_/110-Y_/84-t*.55)))-(hor-20))*S)
    G1=cv2.remap(L["lav1"],mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); f=G1[...,:3]
    if m>.01: G0=cv2.remap(L["lav0"],mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); f=f*luz+G0*(1-luz)
    af=G1[...,3:]*smooth(yy[y0:],hor-12,hor-4)[...,None]; img[y0:]=img[y0:]*(1-af)+f*af
    vz=(.30+.70*luz); n1=NV1[900:1060]*vz; img[900:1060]=img[900:1060]*(1-n1)+c("#ffc676")*n1; img[900:1240]=scr(img[900:1240],NV2[900:1240]*c("#ffa241")*vz)
    # produtor
    sh=1+.10*cam; wB,hB=720,1720; q=warp(L["homem1"],sh,sx,hor,w=wB,h=hB); A=q[...,3:]; Mh=q[...,:3]
    if m>.01: Mh=Mh*luz+warp(L["homem0"],sh,sx,hor,w=wB,h=hB)*(1-luz)
    so=warp(L["sombra"],sh,sx,hor,w=wB,h=hB)[...,None]*luz; img[:hB,:wB]=img[:hB,:wB]*(1-so)*(1-A)+Mh
    AF=np.zeros((H,W,1),np.float32); AF[:hB,:wB]=A
    # luz na frente
    img=scr(img,np.clip(sobe(ray2)[...,None]*c("#ffd892"),0,1)); img=scr(img,np.clip(sobe(g2)[...,None]*c("#ffc062"),0,1))
    x0,x1,y0,y1=int(sx-260),W,int(sy-260),int(sy+260); XX,YY=xx[y0:y1,x0:x1]-sx,yy[y0:y1,x0:x1]-sy; est=np.zeros(XX.shape,np.float32); gi=.13+t*.022
    for j in range(12):
        th=j*np.pi/6+gi; d=np.abs(-XX*np.sin(th)+YY*np.cos(th)); l=XX*np.cos(th)+YY*np.sin(th); comp=(170 if j%2 else 100)*(.9+.14*np.sin(t*1.7+j)); est+=np.where(l>0,np.exp(-(d/(1.1+np.maximum(l,0)*.012))**2)*np.exp(-np.maximum(l,0)/(comp*.42)),0)
    est=cv2.GaussianBlur(est,(0,0),.8)[...,None]*.42*luz**2*(1-.8*AF[y0:y1,x0:x1]); img[y0:y1,x0:x1]=scr(img[y0:y1,x0:x1],np.clip(est*c("#fff1cf"),0,1))
    # base para o texto
    b=bs*(1-.35*AF)*(.55+.45*suave(t,.5,1.7)); img=img*(1-b)+(img*np.array([.30,.42,.30],np.float32)+c("#03140a")*.55)*b
    # folhas perto da camera: descem e balancam
    y0=1080; bal=np.sin(2*np.pi*t*.23); q=warp(L["folhas"],1+.34*cam,540,2010,dx=5*bal,dy=2.5*np.sin(2*np.pi*t*.31+1)-y0,ox=-120,oy=1300,h=H-y0,rot=.35*np.sin(2*np.pi*t*.17+.6)); qa=q[...,3:]; lv=.42+.58*luz; img[y0:]=img[y0:]*(1-qa)+q[...,:3]*lv
    # poeira dourada
    P=np.zeros((H,W),np.uint8)
    for z in PT:
        px=(z["x"]+z["d"]*t+7*np.sin(t*z["f"]*6.28+z["p"])); py=z["y"]-z["v"]*t; py=hor-260+(py-hor+260)%860; g=smooth(np.float32(py),hor-260,hor-120)*(1-smooth(np.float32(py),hor+420,hor+600))
        br=z["b"]*(.55+.45*np.sin(t*2.1+z["p"]*3))*float(g)*(1 if z["r"]<4 else .22)
        if 0<px<W and br>.02: cv2.circle(P,(int(px*16),int(py*16)),max(16,int(z["r"]*16)),float(min(br,1)*255),-1,cv2.LINE_AA,4)
    img=scr(img,(cv2.GaussianBlur(P.astype(np.float32)/255,(0,0),1.3)*.80*luz)[...,None]*(1-.85*AF)*c("#ffe4a6"))
    # brilho, cor, vinheta, grao
    p4=cv2.resize(img,(W//4,H//4),interpolation=cv2.INTER_AREA); p4=cv2.GaussianBlur(np.clip(p4-.72,0,1),(0,0),5.5); img=scr(np.clip(img,0,1),cv2.resize(p4,(W,H))*.55)
    lm=(img@LU)[...,None]; img=lm+(img-lm)*1.03; img=np.clip(img,0,1); img=img*.78+img*img*(3-2*img)*.22; img*=VG
    # letras
    def poe(n,al,dx=0,dy=0,esc=1.,masc=None):
        if al<=.003: return
        a=T[n]; x,y=[int(v) for v in T[n+"_xy"]]; h,w=a.shape[:2]; ix,iy=int(np.floor(dx)),int(np.floor(dy)); x+=ix; y+=iy; dx-=ix; dy-=iy
        if esc!=1: M=np.array([[esc,0,w/2*(1-esc)],[0,esc,h/2*(1-esc)]],np.float32); a=cv2.warpAffine(a,M,(w,h),flags=cv2.INTER_LINEAR)
        if dx or dy: a=cv2.warpAffine(a,np.array([[1,0,dx],[0,1,dy]],np.float32),(w,h),flags=cv2.INTER_LINEAR)
        if masc is not None: a=a*masc
        R=img[y:y+h,x:x+w]; R*=1-a[...,3:]*al; R+=a[...,:3]*al
    h,w=T["feliz"].shape[:2]; fx,fy=T["feliz_xy"]; poe("feliz",1,dx=(fx+w/2-sx)*(sn-1),dy=(fy+h/2-hor)*(sn-1)+dn,esc=1.)
    for j,n in enumerate(["v1","v2","v3","v4","v5"]):
        a=.95+.33*j; poe(n,suave(t,a-.04,a+.36),dx=-34*(1-fora(t,a-.04,a+.70,3)))
    poe("msg",suave(t,2.75,3.45),dy=18*(1-fora(t,2.75,3.75,3))); e=fora(t,.30,1.2,3); poe("logo",suave(t,.30,.85),esc=.92+.08*e)
    ox,oy=(i*37)%64,(i*53)%64; img=img+GR[oy:oy+H,ox:ox+W]
    return cv2.cvtColor((np.clip(img,0,1)*255+.5).astype(np.uint8),cv2.COLOR_RGB2BGR)
if __name__=="__main__":
    if sys.argv[1]=="foto":
        import time
        for v in sys.argv[2:]: a=time.time(); cv2.imwrite(f"video/teste/q_{float(v):05.2f}.png",quadro(int(round(float(v)*FPS)))); print(v,round(time.time()-a,2),"s",flush=True)
    else:
        a,b,s=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; tmp=s[:-4]+"_tmp.mp4"
        f=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","8","-g","180","-bf","0","-profile:v","high","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-video_track_timescale","30000",tmp],stdin=subprocess.PIPE)
        for i in range(a,b):
            f.stdin.write(quadro(i).tobytes())
            if i%30==0: print(i,flush=True)
        f.stdin.close(); assert f.wait()==0; os.replace(tmp,s); print("pronto",s)
