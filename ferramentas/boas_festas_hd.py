"""Arte de Boas festas (árvore de pivôs) em alta definição, redesenhada pelo mesmo roteiro do repositório.

Uso: python3 -I boas_festas_hd.py roteiro.py logo_pequena.png logo_hd.png saida.jpg [K]
K = quantas vezes maior que 1080 x 1350 (padrão 3 -> 3240 x 4050).
"""
import sys, importlib.util
import numpy as np
from PIL import Image, ImageDraw

roteiro, logo_peq, logo_hd, saida = sys.argv[1:5]
K = int(sys.argv[5]) if len(sys.argv) > 5 else 3

spec = importlib.util.spec_from_file_location("bf", roteiro)
bf = importlib.util.module_from_spec(spec); spec.loader.exec_module(bf)
W, H, X = bf.W, bf.H, bf.X
bf.S = 2 * K                                    # desenha no dobro do tamanho final e reduz (bordas suaves)
bf.reduzir = lambda im: im.convert("RGB").resize((W * K, H * K), Image.LANCZOS)


def k(v):
    return int(round(v * K))


def moldura_hd(im):
    """A mesma moldura do roteiro (etiqueta, título, frases, apoio e logo), com tudo multiplicado por K."""
    d = ImageDraw.Draw(im)
    fe = bf.fonte("Bold", 27 * K); te = "VÉSPERA DE NATAL"
    bf.caixa(im, (k(X), k(84), int(k(X) + d.textlength(te, font=fe) + k(48)), k(136)), bf.LIMA, k(10), K=2)
    d = ImageDraw.Draw(im)
    bf.tcv(d, k(X + 24), k(110), te, fe, bf.ESCURO)
    d.text((k(X - 6), k(278)), "Boas festas", font=bf.fonte("Bold", 152 * K), fill=bf.BRANCO, anchor="ls")
    f1, f2 = bf.fonte("Bold", 82 * K), bf.fonte("Bold", 90 * K)
    t1, t2 = "A ceia desta noite", "começa no campo."
    y1a, y1b, y2b = 972, 1078, 1196
    bf.caixa(im, (k(X), k(y1a), int(k(X) + d.textlength(t1, font=f1) + k(54)), k(y1b + 12)), bf.ESCURO, k(12), K=2)
    bf.caixa(im, (k(X), k(y1b), int(k(X) + d.textlength(t2, font=f2) + k(58)), k(y2b)), bf.CREME, k(12), K=2)
    d = ImageDraw.Draw(im)
    bf.tcv(d, k(X + 27), k((y1a + y1b) / 2 + 1), t1, f1, bf.BRANCO)
    bf.tcv(d, k(X + 27), k((y1b + y2b) / 2), t2, f2, bf.ESCURO)
    fa = bf.fonte("Regular", 31 * K)
    d.text((k(X), k(1222)), "Boas festas a cada família que planta,", font=fa, fill=bf.BRANCO)
    d.text((k(X), k(1264)), "colhe e cuida da terra o ano inteiro.", font=fa, fill=bf.BRANCO)
    # logo: a da matriz em alta resolução, no mesmo lugar e tamanho visível da logo pequena da arte original
    lp = Image.open(logo_peq).convert("RGBA"); lw = 215
    esc = lw / lp.width
    bx0, by0, bx1, by1 = lp.getchannel("A").point(lambda v: 255 if v > 16 else 0).getbbox()
    px, py = W - 56 - lw, H - 40 - round(lp.height * esc)          # canto da logo pequena na arte de 1080
    vis_x, vis_y, vis_w = px + bx0 * esc, py + by0 * esc, (bx1 - bx0) * esc
    lh = Image.open(logo_hd).convert("RGBA")
    hx0, hy0, hx1, hy1 = lh.getchannel("A").point(lambda v: 255 if v > 16 else 0).getbbox()
    lh = lh.crop((hx0, hy0, hx1, hy1))
    nw = k(vis_w); nh = round(lh.height * nw / lh.width)
    lh = lh.resize((nw, nh), Image.LANCZOS)
    im.paste(lh, (k(vis_x), k(vis_y)), lh)
    print("logo: visível na original", round(vis_w, 1), "x", round((by1 - by0) * esc, 1), "px; na nova", nw, "x", nh, "(equivale a", round(nw / K, 1), "x", round(nh / K, 1), ")")
    return im


im = moldura_hd(bf.arte_pivos())
print("tamanho final:", im.size)
if saida.lower().endswith(".png"):
    im.save(saida)
else:
    im.save(saida, quality=95, subsampling=0)
