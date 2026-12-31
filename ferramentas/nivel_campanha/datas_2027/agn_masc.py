import cv2,numpy as np,onnxruntime as ort
# recorte do agronomo (BiRefNet) na foto Pexels 9118920
im=cv2.imread("alta/9118920.jpg"); y0,y1,x0,x1=1560,4840,1500,3080; cr=im[y0:y1,x0:x1]
def seg(img,n=1024):
    s=ort.InferenceSession("modelos/BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx",providers=["CPUExecutionProvider"]); r=cv2.cvtColor(cv2.resize(img,(n,n),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB).astype(np.float32)/255
    r=(r-np.array([.485,.456,.406],np.float32))/np.array([.229,.224,.225],np.float32); o=s.run(None,{s.get_inputs()[0].name:r.transpose(2,0,1)[None].astype(np.float32)})[0][0,0]; o=1/(1+np.exp(-o)); o=(o-o.min())/(o.max()-o.min()); return cv2.resize(o,(img.shape[1],img.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1)
a=seg(cr); np.savez_compressed("agn.npz",m=(a*255).astype(np.uint8),cx=np.array([y0,y1,x0,x1]))
k=560/cr.shape[1]; v=cv2.resize(cr,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); m=cv2.resize(a,(v.shape[1],v.shape[0]),interpolation=cv2.INTER_AREA)[...,None]
cv2.imwrite("/tmp/rec.jpg",np.hstack([(v*1.5).clip(0,255).astype(np.uint8),(m*255).repeat(3,2).astype(np.uint8),((v*1.5).clip(0,255)*m+np.array([60,200,60])*(1-m)).astype(np.uint8)]),[cv2.IMWRITE_JPEG_QUALITY,90])
