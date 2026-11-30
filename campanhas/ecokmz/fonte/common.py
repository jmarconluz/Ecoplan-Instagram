"""Peças da campanha ECOKMZ: base comum (fundo, logo, fontes e renderização)."""
import math, random, os, pathlib

VERDE = "#0D3E2B"
VERDE2 = "#0A3122"
LIMA = "#B7DE47"
AMBAR = "#F0B43C"
LOGO = "file:///home/claude/ecoplan-instagram/marca/logo_ecoplan.png"
OUT = pathlib.Path("/home/claude/work/ecokmz/out")
OUT.mkdir(parents=True, exist_ok=True)


def contornos(w, h, seed=7, n_centros=3, op=0.07):
    """Curvas de nível suaves (fundo)."""
    rnd = random.Random(seed)
    paths = []
    for _ in range(n_centros):
        cx, cy = rnd.uniform(0, w), rnd.uniform(0, h)
        fases = [rnd.uniform(0, 6.28) for _ in range(3)]
        for k in range(1, 14):
            r0 = 60 * k
            pts = []
            for i in range(73):
                a = i / 72 * 2 * math.pi
                r = r0 * (1 + 0.16 * math.sin(2 * a + fases[0]) + 0.08 * math.sin(3 * a + fases[1])
                          + 0.05 * math.sin(5 * a + fases[2]))
                pts.append((cx + r * math.cos(a), cy + 0.82 * r * math.sin(a)))
            d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
            paths.append(d)
    return (f'<svg class="contornos" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="{LIMA}" stroke-opacity="{op}" '
            f'stroke-width="2">' + "".join(f'<path d="{d}"/>' for d in paths) + "</g></svg>")


CSS_BASE = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:__W__px;height:__H__px;overflow:hidden;background:#0D3E2B}
body{font-family:'Poppins',sans-serif;color:#fff;position:relative;-webkit-font-smoothing:antialiased}
.contornos{position:absolute;left:0;top:0}
.selo{position:absolute;display:inline-block;background:#B7DE47;color:#0D3E2B;font-weight:700;
 font-size:22px;letter-spacing:1.2px;text-transform:uppercase;padding:9px 16px 8px;border-radius:7px}
.cont{position:absolute;top:58px;right:60px;background:#0A2A1C;color:#fff;font-weight:700;font-size:22px;
 padding:7px 13px;border-radius:9px}
.cont b{color:#B7DE47}
.tit{position:absolute;font-weight:700;line-height:1.16;letter-spacing:-0.5px}
.tit span{display:inline-block;padding:2px 16px 4px;margin:0 0 6px -16px}
.tit .l1{background:rgba(5,30,20,.72)}
.tit .l2{background:#B7DE47;color:#0D3E2B}
.rod{position:absolute;left:64px;bottom:54px;font-size:20px;line-height:1.45;color:rgba(255,255,255,.78);max-width:620px}
.logo{position:absolute;right:58px;bottom:44px;width:190px}
"""


def pagina(w, h, corpo, css="", seed=7, contorno=True):
    base = CSS_BASE.replace("__W__", str(w)).replace("__H__", str(h))
    fundo = contornos(w, h, seed) if contorno else ""
    return (f"<!DOCTYPE html><html lang='pt-BR'><head><meta charset='utf-8'><style>{base}{css}</style>"
            f"</head><body>{fundo}{corpo}</body></html>")


def render(paginas, quality=90):
    """paginas: lista de (nome, w, h, html). Grava JPG em OUT."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome",
                              args=["--no-sandbox", "--allow-file-access-from-files"])
        for nome, w, h, html in paginas:
            f = OUT / f"{nome}.html"
            f.write_text(html, encoding="utf-8")
            pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            pg.goto(f"file://{f}")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(250)
            pg.screenshot(path=str(OUT / f"{nome}.jpg"), type="jpeg", quality=quality)
            pg.close()
        b.close()
