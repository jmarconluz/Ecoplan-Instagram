from kit import *
# tira o predio do horizonte (fundo generico) e separa arvores do ceu
F=rd("alta/u1782768752540-f7daed386b1f.jpg"); oy,ox=2900,900; Q=F[oy:oy+700,ox:ox+2100].copy()
P=np.zeros(Q.shape[:2],np.uint8); cv2.fillPoly(P,[np.array([(728,196),(1262,196),(1268,262),(1222,300),(1212,432),(1030,452),(728,452)],np.int32)],1)
s=.125; q=cv2.resize(Q,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); sk=cv2.resize(P,(q.shape[1],q.shape[0]),interpolation=cv2.INTER_NEAREST); tr=((q[...,2]<.40)).astype(np.uint8); mm=cv2.dilate(np.maximum(sk,tr),np.ones((3,3),np.uint8)); ceu=cv2.inpaint((q*255).astype(np.uint8),mm,6,cv2.INPAINT_TELEA).astype(np.float32)/255; ceu=cv2.resize(cv2.GaussianBlur(ceu,(0,0),2),(Q.shape[1],Q.shape[0]),interpolation=cv2.INTER_CUBIC); ceu+=np.random.default_rng(1).normal(0,.012,Q.shape[:2]+(1,)).astype(np.float32)
a=cv2.GaussianBlur(P.astype(np.float32),(0,0),2.5)[...,None]; Q=Q*(1-a)+ceu*a
yq=np.arange(Q.shape[0],dtype=np.float32)[:,None]; g_=(cv2.dilate(P,np.ones((7,25),np.uint8))*smooth(yq,346,372))[...,None]; Q=Q*(1-g_)+np.array([.055,.085,.030],np.float32)*g_
S0=F[oy+262:oy+262+300,ox+1430:ox+1430+505].copy(); ta=1-smooth(S0[...,2],.26,.40); h,w=ta.shape; yy,xx=np.mgrid[0:h,0:w]; ta=ta*smooth(xx,0,22)*(1-smooth(xx,w-26,w-2))*(1-smooth(yy,h-70,h-6)); y0,x0=292,722; ta=ta[...,None]; Q[y0:y0+h,x0:x0+w]=Q[y0:y0+h,x0:x0+w]*(1-ta)+S0*ta
F[oy:oy+700,ox:ox+2100]=Q; B=cv2.GaussianBlur(F[...,2],(0,0),1.5); m=1-smooth(B,.30,.43); m[:2560]=0; m[3900:]=1
o=cv2.morphologyEx(m[2560:3900],cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); m[2560:3900]=o
F=F[:7300]; cv2.imwrite("agn_campo.png",cv2.cvtColor((cv2.resize(F,(3400,int(7300*.68)),interpolation=cv2.INTER_AREA).clip(0,1)*255+.5).astype(np.uint8),cv2.COLOR_RGB2BGR)); np.savez_compressed("agn_arv.npz",m=(cv2.resize(m[:7300],(3400,int(7300*.68)),interpolation=cv2.INTER_AREA).clip(0,1)*255).astype(np.uint8))
v=F[2700:3900,600:3100]; mv=m[2700:3900,600:3100,None]; cv2.imwrite("/tmp/p.jpg",cv2.cvtColor((np.vstack([v,v*mv+np.array([1,0,1],np.float32)*(1-mv)])[::2,::2].clip(0,1)*255).astype(np.uint8),cv2.COLOR_RGB2BGR))
