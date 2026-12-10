import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
R="/home/claude/ecoplan-instagram/"
F="/root/.fonts/Poppins-{}.ttf"
def apagar(im, box, delta=22):
    a=np.asarray(im).astype(np.int16); x0,y0,x1,y1=box
    lum=a[y0:y1,x0:x1].mean(axis=2); fundo=np.median(lum)
    m=np.zeros(a.shape[:2],np.uint8); m[y0:y1,x0:x1]=((lum>fundo+delta)*255).astype(np.uint8)
    m=cv2.dilate(m,np.ones((7,7),np.uint8))
    res=cv2.inpaint(cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2BGR),m,7,cv2.INPAINT_TELEA)
    return Image.fromarray(cv2.cvtColor(res,cv2.COLOR_BGR2RGB))
def bloco_carrossel(im):
    a=np.asarray(im).astype(np.int16); H,W=a.shape[:2]
    lime=(a[:,:,1]>190)&(a[:,:,0]>140)&(a[:,:,2]<130)
    rows=[y for y in range(int(H*.55),int(H*.88)) if lime[y,40:820].sum()>150]
    cb=max(rows)  # fundo do chip
    br=(a.min(axis=2)>150)|lime
    tr=[y for y in range(cb+8,int(H*.90)) if br[y,40:820].sum()>3]
    return (40,tr[0]-6,830,tr[-1]+8), tr[0]
def txt(im, xy, s, size, peso="SemiBold", cor=(255,255,255), destaque=None):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(F.format(peso),size)
    if destaque:
        a,b=s.split(destaque); x,y=xy
        d.text((x,y),a,font=f,fill=cor); x+=d.textlength(a,font=f)
        d.text((x,y),destaque,font=f,fill=(183,222,71)); x+=d.textlength(destaque,font=f)
        d.text((x,y),b,font=f,fill=cor)
    else: d.text(xy,s,font=f,fill=cor)
    return im
CAR=["2026/12/2026-12-11_topografia/slide-5-v0212.jpg","2026/12/2026-12-17_matricula/slide-5-v0212.jpg","2026/12/2026-12-26_agenda-da-virada/slide-4-v0212.jpg","2027/01/2027-01-07_lei-antidesmatamento-ue/slide-3-v0212.jpg","2027/01/2027-01-10_ccir/slide-5-v0212.jpg","2027/01/2027-01-16_defesa-auto-de-infracao/slide-5-v0212.jpg","2027/01/2027-01-28_demarcacao-de-divisas/slide-5-v0212.jpg"]
out={}
for f in CAR:
    im=Image.open(R+f).convert("RGB"); box,y=bloco_carrossel(im)
    im=apagar(im,box); im=txt(im,(64,y),"ou fale com a Ecoplan pelo direct.",34,"Medium",destaque="direct")
    o=f.replace("-v0212.jpg","-v1012.jpg"); im.save(R+o,quality=93); out[f]=o
ST=[("2026/12/2026-12-11_topografia/story-v0212.jpg",(61,1232,847,1379),(90,1286),"Vai irrigar ou abrir estrada? Chame no direct."),
    ("2026/12/2026-12-17_matricula/story-v0212.jpg",(61,1343,986,1490),(90,1397),"A Ecoplan acompanha cada etapa. Chame no direct."),
    ("2026/12/2026-12-29_institucional/story-v0212.jpg",(70,1440,600,1600),(78,1470),"Comece por um contato no direct."),
    ("2026/11/2026-11-18_story-supressao-vegetacao/story-v0312.jpg",(55,1290,620,1480),(64,1300),"Planeje com a Ecoplan pelo direct.")]
for f,box,xy,s in ST:
    im=Image.open(R+f).convert("RGB"); im=apagar(im,box); im=txt(im,xy,s,(28 if "Chame" in s else 34),"Bold",destaque="direct")
    o=f.rsplit("/",1)[0]+"/story-v1012.jpg"; im.save(R+o,quality=93); out[f]=o
import json; json.dump(out,open("/home/claude/semtel/out.json","w"),indent=1)
fs=list(out.values())
W=Image.new('RGB',(6*360,2*640),'white')
for i,f in enumerate(fs):
    im=Image.open(R+f); im.thumbnail((350,630)); W.paste(im,((i%6)*360,(i//6)*640))
W.save('/tmp/semtel.jpg')
