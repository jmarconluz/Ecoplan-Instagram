from kit import *
# recorte da arvore na foto Pexels 1128122 (coordenadas base 1000): escuro contra o ceu, verde contra os morros
E=3.712; im=rd("alta/1128122.jpg"); u0,u1,v0,v1=470,930,535,955; cr=im[int(v0*E):int(v1*E),int(u0*E):int(u1*E)]; L=cv2.GaussianBlur(cr@LU,(0,0),1.8); yy,xx=np.mgrid[0:cr.shape[0],0:cr.shape[1]]; u=xx/E+u0; v=yy/E+v0
pol=np.array([(512,730),(520,690),(552,646),(590,622),(628,606),(660,578),(712,570),(790,576),(836,606),(858,650),(862,716),(884,800),(884,856),(866,872),(740,880),(600,882),(566,862),(536,820)],np.float32); P=np.zeros(L.shape,np.uint8); cv2.fillPoly(P,[((pol-np.array([u0,v0]))*E).astype(np.int32)],1); P=cv2.GaussianBlur(P.astype(np.float32),(0,0),5)
gb=cv2.GaussianBlur(cr[...,1]-cr[...,2],(0,0),4.0); vd=smooth(gb,-.006,.014); pe=smooth(cv2.GaussianBlur(cr@LU,(0,0),4),.0,1)*0+1-smooth(cv2.GaussianBlur(cr@LU,(0,0),4),.045,.085); gate=np.maximum(np.maximum(vd,pe),1-smooth(v,768,784))
m=(1-smooth(L,.205,.32))*gate*P; tr=smooth(u,674,678)*(1-smooth(u,706,711))*smooth(v,855,866)*(1-smooth(v,924,932))*(1-smooth(L,.12,.20)); m=np.maximum(m,tr)
n,lab,st,_=cv2.connectedComponentsWithStats((m>.4).astype(np.uint8)); k=1+np.argmax(st[1:,4]); ok=np.zeros(n,bool); ok[k]=True
for i in range(1,n): ok[i]=ok[i] or st[i,4]>2600
m=m*cv2.dilate(ok[lab].astype(np.uint8)*(lab>0),np.ones((7,7),np.uint8)); np.savez_compressed("nat.npz",m=(m.clip(0,1)*255).astype(np.uint8),cx=np.array([u0,u1,v0,v1]),hull=(cv2.dilate((P>.1).astype(np.uint8),np.ones((45,45),np.uint8))*255))
g=(cr**.75*1.15).clip(0,1); o=np.hstack([g,np.repeat(m[...,None],3,2),g*m[...,None]+np.array([.75,.1,.6],np.float32)*(1-m[...,None])]); cv2.imwrite("/tmp/m.jpg",cv2.cvtColor((cv2.resize(o,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA).clip(0,1)*255).astype(np.uint8),cv2.COLOR_RGB2BGR))
