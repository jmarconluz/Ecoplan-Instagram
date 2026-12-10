import cv2, numpy as np, sys, subprocess, json
exec(open(__file__.rsplit("/",1)[0]+"/fix_reel2.py").read().split("D=ed")[0].replace("src,dst,cfg=sys.argv[1],sys.argv[2],json.loads(sys.argv[3])","src,dst,cfg=sys.argv[1],sys.argv[2],json.loads(sys.argv[3])"))
reg=lambda f: f[Y0:Y1,X0:X1].astype(np.float32)
L=reg(last); E=reg(ed); M=reg(fr[t-1]); Bg=reg(fr[cfg["bg"]])
X=np.stack([M.ravel(),L.ravel(),Bg.ravel()],1)
out=fr[:t]
for i in range(t,len(fr)):
    y=reg(fr[i]).ravel()
    c,*_=np.linalg.lstsq(X,y,rcond=None)
    new=c[0]*M+c[1]*E+c[2]*Bg
    resid=y-X@c
    o=fr[i].astype(np.float32); o[Y0:Y1,X0:X1]=new+resid.reshape(new.shape)*0  
    out.append(np.clip(o,0,255).astype(np.uint8))
    if i%6==0: print(i,np.round(c,2),round(float(np.abs(resid).mean()),1))
h,w_=last.shape[:2]
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{w_}x{h}","-r","30","-i","-","-i",src,"-map","0:v","-map","1:a?","-c:v","libx264","-crf","18","-preset","slow","-pix_fmt","yuv420p","-c:a","copy","-shortest","-movflags","+faststart",dst],stdin=subprocess.PIPE)
for fm in out: p.stdin.write(fm.tobytes())
p.stdin.close(); p.wait()
