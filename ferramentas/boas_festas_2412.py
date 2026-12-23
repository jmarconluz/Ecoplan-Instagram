"""Arte do feed de Boas festas (24/12/2026), refeita em 23/12/2026 com a família mais variada.

A ilustração de fundo (sem texto) vem pronta; aqui entram a etiqueta, o título, as faixas,
o texto de apoio e a logo, no visual da peça aprovada em 27/11/2026.

Uso: python3 boas_festas.py base.png logo.png saida.jpg
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = "/usr/share/fonts/truetype/google-fonts/Poppins-{}.ttf"
W, H = 1080, 1350
LIMA, ESCURO, CREME, BRANCO = (183, 222, 71), (5, 38, 22), (245, 246, 237), (255, 255, 255)
FUNDO = (9, 33, 20)
X = 60


def fonte(p, t):
    return ImageFont.truetype(F.format(p), t)


def grad(im, y0, y1, cor, a0, a1):
    """Véu de cor `cor` entre y0 e y1, com opacidade de a0 a a1 (curva suave)."""
    a = np.asarray(im).astype(np.float32)
    t = np.clip((np.arange(H) - y0) / float(y1 - y0), 0, 1)
    t = t * t * (3 - 2 * t)
    alfa = (a0 + (a1 - a0) * t)[:, None, None]
    if y0 < y1:
        alfa[: min(y0, y1)] = a0
    a = a * (1 - alfa) + np.array(cor, np.float32) * alfa
    return Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8))


def caixa(im, box, cor, raio, S=4):
    x0, y0, x1, y1 = box
    m = Image.new("L", ((x1 - x0) * S, (y1 - y0) * S), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, (x1 - x0) * S - 1, (y1 - y0) * S - 1), radius=raio * S, fill=255)
    m = m.resize((x1 - x0, y1 - y0), Image.LANCZOS)
    im.paste(Image.new("RGB", (x1 - x0, y1 - y0), cor), (x0, y0), m)


def texto_centro_v(d, x, yc, s, f, cor, ref="Ag"):
    """Escreve `s` com o meio da altura das maiúsculas em yc."""
    b = f.getbbox("H")
    d.text((x, yc - (b[1] + b[3]) / 2), s, font=f, fill=cor)


def main(base, logo, saida):
    im = Image.open(base).convert("RGB")
    assert im.size == (W, H), im.size
    # véus: leve em cima (título) e fechando em verde-escuro embaixo (faixas, apoio e logo)
    im = grad(im, 330, 0, (4, 14, 22), 0.0, 0.24)
    im = grad(im, 915, 1075, FUNDO, 0.0, 1.0)
    d = ImageDraw.Draw(im)

    # etiqueta
    fe = fonte("Bold", 27)
    te = "VÉSPERA DE NATAL"
    we = d.textlength(te, font=fe)
    caixa(im, (X, 122, int(X + we + 48), 174), LIMA, 10)
    d = ImageDraw.Draw(im)
    texto_centro_v(d, X + 24, 148, te, fe, ESCURO)

    # título com sombra suave
    ft = fonte("Bold", 144)
    som = Image.new("L", (W, H), 0)
    ImageDraw.Draw(som).text((X - 6, 300 + 5), "Boas festas", font=ft, fill=255, anchor="ls")
    som = som.filter(ImageFilter.GaussianBlur(10))
    im.paste(Image.new("RGB", (W, H), (2, 10, 8)), (0, 0), som)
    d = ImageDraw.Draw(im)
    d.text((X - 6, 300), "Boas festas", font=ft, fill=(250, 247, 232), anchor="ls")

    # faixas
    f1, f2 = fonte("Bold", 78), fonte("Bold", 86)
    t1, t2 = "A ceia desta noite", "começa no campo."
    y1a, y1b, y2b = 968, 1070, 1184
    caixa(im, (X, y1a, int(X + d.textlength(t1, font=f1) + 52), y1b + 12), ESCURO, 12)
    caixa(im, (X, y1b, int(X + d.textlength(t2, font=f2) + 56), y2b), CREME, 12)
    d = ImageDraw.Draw(im)
    texto_centro_v(d, X + 26, (y1a + y1b) / 2 + 1, t1, f1, BRANCO)
    texto_centro_v(d, X + 26, (y1b + y2b) / 2, t2, f2, ESCURO)

    # apoio
    fa = fonte("Regular", 31)
    d.text((X, 1212), "Boas festas a cada família que planta,", font=fa, fill=BRANCO)
    d.text((X, 1255), "colhe e cuida da terra o ano inteiro.", font=fa, fill=BRANCO)

    # logo, sem fundo, no canto inferior direito
    lg = Image.open(logo).convert("RGBA")
    lw = 215
    lg = lg.resize((lw, round(lg.height * lw / lg.width)), Image.LANCZOS)
    im.paste(lg, (W - 56 - lw, H - 44 - lg.height), lg)

    im.save(saida, quality=94, subsampling=0)
    print("ok", saida, im.size)


if __name__ == "__main__":
    main(*sys.argv[1:4])
