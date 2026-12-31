from kit import *
im=rd("alta/32601600.jpg"); L=im@LU; m=1-smooth(cv2.GaussianBlur(L,(0,0),1.6),.135,.27)
y,x=np.mgrid[0:im.shape[0],0:im.shape[1]]; m[(y>4780)&(x>2930)]=0       # arvores ao fundo, a direita
n,lab,st,_=cv2.connectedComponentsWithStats((m>.5).astype(np.uint8)); k=1+np.argmax(st[1:,4]); keep=cv2.dilate((lab==k).astype(np.uint8),np.ones((9,9),np.uint8)); m=m*keep
lim=np.zeros(m.shape,np.uint8); lim[2224:2378,2300:2440]=1   # sem oculos: contorno da testa ao nariz
f=np.zeros(m.shape,np.uint8); cv2.fillPoly(f,[np.array([(2250,2190),(2358,2222),(2346,2262),(2342,2300),(2346,2336),(2364,2360),(2392,2386),(2392,2400),(2250,2400)],np.int32)],1); m=np.where(lim>0,0,m); m=np.maximum(m,cv2.GaussianBlur(f.astype(np.float32),(0,0),2.2))
inv=(m<.5).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if st[i,4]<9000 or (300<st[i,0]<1500 and st[i,1]>3500 and st[i,4]<400000): m[cv2.dilate((lab==i).astype(np.uint8),np.ones((15,15),np.uint8))>0]=1   # fecha tambem o vao do braco
np.savez_compressed("agr.npz",m=(m*255).astype(np.uint8)); a=(np.concatenate([m[...,None]*np.array([1,1,1])],-1)*255).astype(np.uint8)
v=np.hstack([cv2.resize(a,(860,1290)),cv2.resize(a[1600:3000,1100:2700],(1474,1290))]); cv2.imwrite("/tmp/m.jpg",v)
