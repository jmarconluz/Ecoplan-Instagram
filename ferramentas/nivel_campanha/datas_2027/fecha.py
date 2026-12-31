# grava as peças na medida do Metricool em final/ (1080x1350, 1080x1920 e 1200x900), a partir dos PNG em alta feitos por foto.py 2
import sys
from pathlib import Path
from PIL import Image,ImageCms
T={"feed":(1080,1350),"story":(1080,1920),"google":(1200,900)}; F=Path("final"); F.mkdir(exist_ok=True); srgb=ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
for n in sys.argv[1:] or ("amb","bar","agr","agn","nat"):
    for f,t in T.items(): Image.open(f"{n}_{f}.png").convert("RGB").resize(t,Image.LANCZOS).save(F/f"{n}_{f}.jpg",quality=94,subsampling=0,icc_profile=srgb); print(n,f)
