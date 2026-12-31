"""Letras do video, uma por arquivo, fundo transparente: feliz, v1..v5, msg, logo. uso: python3 video/texto.py"""
import io,os,numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")); AQUI=os.getcwd()
from PIL import Image
from playwright.sync_api import sync_playwright
H='''<!doctype html><meta charset="utf-8"><base href="file://AQUI/arte/"><link rel="stylesheet" href="base.css"><style>body{background:transparent!important}.x{visibility:hidden}.x.on,.x.on *{visibility:visible}</style>
<div class="a" style="width:1080px;height:1920px">
<div id="feliz" class="fz x" style="left:70px;top:216px;font-size:246px;padding:40px;margin:-40px">Feliz</div>
<div class="v" style="left:600px;top:1072px;font-size:66px"><b id="v1" class="x">Fé</b><b id="v2" class="x">Paz</b><b id="v3" class="x">Saúde</b><b id="v4" class="x">União</b><b id="v5" class="x">Fartura</b></div>
<div id="msg" class="s x" style="left:602px;top:1404px;font-size:27px;line-height:1.34;white-space:nowrap">A Ecoplan deseja a você<br>e à sua família que tudo isso<br>seja semeado no primeiro<br>dia do ano e colhido<br>em todos os outros.</div>
<img id="logo" class="l x" src="../../arte/logo.png" style="left:86px;top:1410px;width:400px">
</div>'''
H=H.replace("AQUI",AQUI); open("arte/anim.html","w").write(H); o={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"]); g=b.new_page(viewport={"width":1080,"height":1920},device_scale_factor=1); g.goto(f"file://{AQUI}/arte/anim.html"); g.evaluate("document.fonts.ready"); g.wait_for_timeout(400)
    for i in ["feliz","v1","v2","v3","v4","v5","msg","logo"]:
        g.evaluate("i=>document.querySelectorAll('.x').forEach(e=>e.classList.toggle('on',e.id==i))",i); im=Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert("RGBA"); bb=im.getchannel("A").point(lambda v:255 if v>2 else 0).getbbox()
        bb=(max(0,bb[0]-6),max(0,bb[1]-6),min(1080,bb[2]+6),min(1920,bb[3]+6)); a=np.asarray(im.crop(bb),np.float32)/255; a[...,:3]*=a[...,3:]; o[i]=a; o[i+"_xy"]=np.array(bb[:2]); print(i,bb)
    b.close()
np.savez("video/texto.npz",**o)
