# põe o texto (arte/<peça>_<formato>.html) sobre a cena. Uso: python3 foto.py 2 agr_feed agr_story agr_google     (2 = alta, para WhatsApp)
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
T={"feed":(1080,1350),"story":(1080,1920),"google":(1200,900)}; A=Path(__file__).resolve().parent; esc=float(sys.argv[1])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
    for n in sys.argv[2:]:
        w,h=T[n.split("_")[1]]; g=b.new_page(viewport={"width":w,"height":h},device_scale_factor=esc); g.goto((A/"arte"/f"{n}.html").as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(400); g.screenshot(path=str(A/f"{n}.png")); g.close(); print(n)
    b.close()
