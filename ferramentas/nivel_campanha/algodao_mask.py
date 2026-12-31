import numpy as np, cv2, sys
from PIL import Image
from rembg import remove,new_session
Image.MAX_IMAGE_PIXELS=None
a=Image.open("alta/34281523.jpg").convert("RGB").crop((0,0,4000,5000)).resize((1600,2000),Image.LANCZOS)
c=a.crop((0,440,1100,1500))
s=new_session(sys.argv[1]); m=remove(c,session=s,only_mask=True)
M=Image.new("L",a.size,0); M.paste(m,(0,440)); M.save(f"alg_{sys.argv[1]}.png")
v=np.asarray(a).astype(float); k=np.asarray(M)[...,None]/255.; g=np.array([255,0,120.])
Image.fromarray((v*k+g*(1-k)).astype(np.uint8)).resize((800,1000)).save(f"alg_{sys.argv[1]}.jpg",quality=88)
