# uso: foto.py feed 1080 1350 2 | story 1080 1920 2 | google 1200 900 2   (o ultimo numero e a escala: 2 = alta, para WhatsApp)
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
nome,w,h,esc=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); A=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
    g=b.new_page(viewport={"width":w,"height":h},device_scale_factor=esc); g.goto((A/"arte"/f"{nome}.html").as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(400)
    g.screenshot(path=str(A/f"{nome}.png")); b.close()
