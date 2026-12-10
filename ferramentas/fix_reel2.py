import cv2, numpy as np, sys, subprocess, json
from PIL import Image, ImageDraw, ImageFont
F="/root/.fonts/Poppins-{}.ttf"
src,dst,cfg=sys.argv[1],sys.argv[2],json.loads(sys.argv[3])
x0,y0,x1,y1=cfg["box"]; X0,Y0,X1,Y1=cfg["paste"]; t,s=cfg["t"],cfg["s"]
cap=cv2.VideoCapture(src); fr=[]
while True:
    ok,f=cap.read()
    if not ok: break
    fr.append(f)
last=fr[-1]
O=last[y0:y1,x0:x1].astype(np.float32)
lum=O.mean(axis=2); m=((lum>np.median(lum)+22)*255).astype(np.uint8)
m=cv2.dilate(m,np.ones((7,7),np.uint8))
full=np.zeros(last.shape[:2],np.uint8); full[y0:y1,x0:x1]=m
ed=cv2.inpaint(last,full,7,cv2.INPAINT_TELEA)
im=Image.fromarray(cv2.cvtColor(ed,cv2.COLOR_BGR2RGB)); d=ImageDraw.Draw(im)
f=ImageFont.truetype(F.format("Bold"),cfg["size"]); x,y=cfg["xy"]
a,b=cfg["text"].split("direct")
d.text((x,y),a,font=f,fill=(255,255,255)); x+=d.textlength(a,font=f)
d.text((x,y),"direct",font=f,fill=(183,222,71)); x+=d.textlength("direct",font=f)
d.text((x,y),b,font=f,fill=(255,255,255)); print("fim do texto x=",x)
ed=cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2BGR)
D=ed[Y0:Y1,X0:X1].astype(np.float32)-last[Y0:Y1,X0:X1].astype(np.float32)
def fix(fm):
    o=fm.astype(np.float32); o[Y0:Y1,X0:X1]+=D; return np.clip(o,0,255).astype(np.uint8)
out=fr[:t]
A=fr[t-1].astype(np.float32); Bf=fix(fr[s]).astype(np.float32); n=s-t+1
for k in range(t,s):
    w=(k-t+1)/n; w=w*w*(3-2*w)
    out.append(np.clip(A*(1-w)+Bf*w,0,255).astype(np.uint8))
out+= [fix(fm) for fm in fr[s:]]
cv2.imwrite(dst+".png",out[-1])
h,w_=last.shape[:2]
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{w_}x{h}","-r","30","-i","-","-i",src,"-map","0:v","-map","1:a?","-c:v","libx264","-crf","18","-preset","slow","-pix_fmt","yuv420p","-c:a","copy","-shortest","-movflags","+faststart",dst],stdin=subprocess.PIPE)
for fm in out: p.stdin.write(fm.tobytes())
p.stdin.close(); p.wait()
