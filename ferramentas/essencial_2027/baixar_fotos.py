# -*- coding: utf-8 -*-
# Baixa de novo as fotos usadas nas artes (Pexels e Unsplash, licença livre, sem crédito obrigatório).
# "corte_de_cima" é a parte do céu cortada (0.36 = 36% da altura), para o assunto ficar à vista na capa.
import json,subprocess
from pathlib import Path
from PIL import Image
A=Path(__file__).resolve().parent; (A/"fotos").mkdir(exist_ok=True)
for n,f in json.load(open(A/"fotos.json",encoding="utf-8")).items():
    d=A/"fotos"/f"{n}.jpg"
    subprocess.run(["curl","-s","-m","60","-o",str(d),f["url"]],check=True)
    if f.get("corte_de_cima"):
        im=Image.open(d).convert("RGB"); w,h=im.size
        im.crop((0,round(h*f["corte_de_cima"]),w,h)).save(d,quality=93)
