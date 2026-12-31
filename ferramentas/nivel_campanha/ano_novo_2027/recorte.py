import cv2,numpy as np,onnxruntime as ort,time,sys
# recorte do produtor (BiRefNet) + mascara de ceu; grava em escala de trabalho 2400 px de largura
im=cv2.imread("alta/13463293.jpg"); H,W=im.shape[:2]
def seg(img,mod,n=1024):
    s=ort.InferenceSession(mod,providers=["CPUExecutionProvider"]); r=cv2.cvtColor(cv2.resize(img,(n,n),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB).astype(np.float32)/255
    if "isnet" in mod: r=(r-.5)
    else: r=(r-np.array([.485,.456,.406],np.float32))/np.array([.229,.224,.225],np.float32)
    o=s.run(None,{s.get_inputs()[0].name:r.transpose(2,0,1)[None].astype(np.float32)})[0][0,0]
    if "isnet" not in mod: o=1/(1+np.exp(-o))
    o=(o-o.min())/(o.max()-o.min()); return cv2.resize(o,(img.shape[1],img.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1)
t=time.time(); y0=int(H*.30); cr=im[y0:]
a=np.zeros((H,W),np.float32); a[y0:]=seg(cr,"modelos/BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx"); print("birefnet",round(time.time()-t,1))
np.save("homem_a.npy",a.astype(np.float16))
k=700/W; v=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); m=cv2.resize(a,(v.shape[1],v.shape[0]),interpolation=cv2.INTER_AREA)[...,None]
cv2.imwrite("/tmp/rec.jpg",np.hstack([v,(m*255).repeat(3,2).astype(np.uint8),(v*m+np.array([60,200,60])*(1-m)).astype(np.uint8)]),[cv2.IMWRITE_JPEG_QUALITY,90])
