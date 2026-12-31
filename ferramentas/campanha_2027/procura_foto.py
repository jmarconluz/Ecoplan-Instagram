# -*- coding: utf-8 -*-
# Procura de foto nova para a cena, sem site de busca: folhas de miniaturas do Pexels por número. Fotos do mesmo ensaio têm números vizinhos.
# Uso: python3 procura_foto.py perto 31226932 34031020      miniaturas em volta de cada número (24 para cada lado), sem rosto e com cara de campo
#      python3 procura_foto.py faixa 31226900-31226980      miniaturas de uma faixa
#      python3 procura_foto.py grade 31226915 31226934      as escolhidas em tamanho maior, para olhar melhor
# As folhas saem em ./busca. O número está no canto de cada foto; em fundo vermelho = foto já usada (não usar). Depois de escolher, conferir com ../capas_foto/conferir_repeticao.py.
import sys,os,re,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
A=Path(__file__).resolve().parent; B=Path("busca"); B.mkdir(exist_ok=True); F=str(A.parents[1]/"marca/fontes/OpenSans-Bold.ttf")
def usadas():
    u=set()
    for p in [*[q for q in A.parents[1].glob("ferramentas/**/*.py") if q.name!="cena.py"],*A.parents[1].glob("ferramentas/**/*.json"),*A.parents[1].glob("20*/**/legenda.md")]:
        try: u|=set(re.findall(r"(?<!\d)(\d{5,8})(?!\d)",p.read_text(encoding="utf-8",errors="ignore")))
        except OSError: pass
    return u
def pega(i,h):
    p=B/f"{h}_{i}.jpg"
    if not p.exists(): subprocess.run(["curl","-s","-f","-m","25","-o",str(p),f"https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&h={h}"])
    return p if p.exists() and p.stat().st_size>1500 else None
def rostos():
    x=B/"face.xml"
    if not x.exists(): subprocess.run(["curl","-s","-f","-L","-m","40","-o",str(x),"https://raw.githubusercontent.com/opencv/opencv/4.x/data/haarcascades/haarcascade_frontalface_default.xml"])
    return cv2.CascadeClassifier(str(x)) if x.exists() else None
def folha(ids,h,cols,w,hh,nome):
    U=usadas(); f=ImageFont.truetype(F,14); S=Image.new("RGB",(cols*w,((len(ids)+cols-1)//cols)*hh),"#111"); d=ImageDraw.Draw(S)
    for j,i in enumerate(ids):
        p=pega(i,h); x=(j%cols)*w+2; y=(j//cols)*hh+1
        if p: m=Image.open(p).convert("RGB"); m.thumbnail((w-4,hh-4)); S.paste(m,(x,y))
        r=str(i) in U; d.rectangle((x,y,x+f.getlength(str(i))+8,y+19),fill="#c62828" if r else "#111"); d.text((x+4,y),str(i),font=f,fill="#fff")   # número no canto da própria foto
    S.save(B/nome,quality=84); print(B/nome,len(ids),"fotos")
if __name__=="__main__":
    if len(sys.argv)<3: sys.exit("Uso: python3 procura_foto.py perto|faixa|grade números...")
    modo,arg=sys.argv[1],sys.argv[2:]
    if modo=="grade": folha([int(a) for a in arg],420,6,260,220,"grade.jpg"); sys.exit()
    fx=[(int(a)-24,int(a)+24) for a in arg] if modo=="perto" else [tuple(map(int,a.split("-"))) for a in arg]
    ids=sorted({i for a,b in fx for i in range(a,b+1)})
    with ThreadPoolExecutor(12) as ex: ok=[i for i,p in zip(ids,ex.map(lambda i:pega(i,200),ids)) if p]
    fc=rostos(); bons=[]
    for i in ok:
        im=cv2.imread(str(B/f"200_{i}.jpg"))
        if im is None or (fc is not None and len(fc.detectMultiScale(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),1.1,6,minSize=(18,18)))): continue
        H,s,v=cv2.split(cv2.cvtColor(im,cv2.COLOR_BGR2HSV))
        if s.mean()>=22 and ((H>22)&(H<88)&(s>45)).mean()+((H>5)&(H<=22)&(s>55)).mean()*.8+((H>88)&(H<130)&(s>25)).mean()*.7>.42: bons.append(i)
    print("existem",len(ok),"com cara de campo",len(bons))
    for k in range(0,len(bons),72): folha(bons[k:k+72],200,9,170,150,f"perto_{k//72}.jpg")
