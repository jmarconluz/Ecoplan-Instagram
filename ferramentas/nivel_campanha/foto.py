# Transforma arte/<nome>.html em imagem. Uso: python3 foto.py ana 1350 [escala]   (escala 1 = 1080 px; 2 = 2160 px, para WhatsApp)
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
A=Path(__file__).resolve().parent; nome=sys.argv[1]; h=int(sys.argv[2]) if len(sys.argv)>2 else 1350; esc=float(sys.argv[3]) if len(sys.argv)>3 else 1
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
    g=b.new_page(viewport={"width":1080,"height":h},device_scale_factor=esc); g.goto((A/"arte"/f"{nome}.html").as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(300)
    g.screenshot(path=str(A/f"{nome}.png")); b.close()
