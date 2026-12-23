"""Arte do feed de Boas festas (24/12/2026), versão equilibrada de 23/12/2026.

Pedido do dono da conta: "a arte está muito carregada; não estamos conseguindo prestar atenção
no que está escrito; precisa ter equilíbrio". O título sai de cima da ilustração e ganha uma faixa
calma, verde-escura, só para ele; a ilustração fica numa faixa limpa no meio, sem texto por cima;
as frases, o apoio e a logo ficam embaixo, sobre o verde-escuro.

Uso: python3 boas_festas_v4.py ilustracao.png logo.png saida.jpg
"""
import sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

F = "/usr/share/fonts/truetype/google-fonts/Poppins-{}.ttf"
W, H = 1080, 1350
LIMA, ESCURO, CREME, BRANCO = (183, 222, 71), (5, 38, 22), (245, 246, 237), (255, 255, 255)
FUNDO = (9, 33, 20)
X = 60
DESCE = 50          # a ilustração desce 50 px para a faixa do título caber em cima
TOPO0, TOPO1 = 262, 372      # o verde do título vai até TOPO0 e some até TOPO1
BASE0, BASE1 = 905, 1040     # a ilustração some no verde entre BASE0 e BASE1


def fonte(p, t):
    return ImageFont.truetype(F.format(p), t)


def realce(bgr, ganho=1.18, gama=0.82, wb=(1.0, 1.05, 1.16), sat=0.84, usm=(1.1, 0.6), claridade=0.06):
    """Mais luz e menos âmbar, com cor e contraste contidos para não disputar com o texto."""
    a = bgr[:, :, ::-1].astype(np.float32) / 255.0 * np.array(wb, np.float32)
    L = 0.2126 * a[:, :, 0] + 0.7152 * a[:, :, 1] + 0.0722 * a[:, :, 2]
    L2 = np.power(np.clip(L * ganho, 0, None), gama)
    L2 = np.where(L2 > 0.82, 0.82 + (1 - np.exp(-(L2 - 0.82) / 0.18)) * 0.18, L2)
    a = a * (L2 / np.maximum(L, 1e-4))[:, :, None]
    L3 = (0.2126 * a[:, :, 0] + 0.7152 * a[:, :, 1] + 0.0722 * a[:, :, 2])[:, :, None]
    a = np.clip(L3 + (a - L3) * sat, 0, 1)
    f = a * 255.0
    f = f + (f - cv2.GaussianBlur(f, (0, 0), 28)) * claridade
    f = f + (f - cv2.GaussianBlur(f, (0, 0), usm[0])) * usm[1]
    return np.clip(f + 0.5, 0, 255).astype(np.uint8)   # RGB


def suave(y, y0, y1):
    t = np.clip((y - y0) / float(y1 - y0), 0, 1)
    return t * t * (3 - 2 * t)


def caixa(im, box, cor, raio, S=4):
    x0, y0, x1, y1 = box
    m = Image.new("L", ((x1 - x0) * S, (y1 - y0) * S), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, (x1 - x0) * S - 1, (y1 - y0) * S - 1), radius=raio * S, fill=255)
    im.paste(Image.new("RGB", (x1 - x0, y1 - y0), cor), (x0, y0), m.resize((x1 - x0, y1 - y0), Image.LANCZOS))


def texto_centro_v(d, x, yc, s, f, cor):
    b = f.getbbox("H")
    d.text((x, yc - (b[1] + b[3]) / 2), s, font=f, fill=cor)


def main(base, logo, saida):
    src = realce(cv2.imread(base, cv2.IMREAD_COLOR))
    assert src.shape[:2] == (H, W)
    tela = np.empty((H, W, 3), np.float32)
    tela[:] = FUNDO
    tela[DESCE:] = src[: H - DESCE]
    # véus: o verde do título em cima e o verde das frases embaixo; laterais levemente mais escuras
    y = np.arange(H, dtype=np.float32)
    a_topo = 1 - suave(y, TOPO0, TOPO1)
    a_base = suave(y, BASE0, BASE1)
    alfa = np.maximum(a_topo, a_base)[:, None, None]
    x = np.arange(W, dtype=np.float32)
    lado = 1 - 0.16 * np.clip(np.abs(x - W / 2) / (W / 2) - 0.72, 0, 1)[None, :, None] / 0.28
    tela = tela * lado
    tela = tela * (1 - alfa) + np.array(FUNDO, np.float32) * alfa
    im = Image.fromarray(np.clip(tela + 0.5, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)

    # etiqueta e título, sobre o verde
    fe = fonte("Bold", 27)
    te = "VÉSPERA DE NATAL"
    caixa(im, (X, 62, int(X + d.textlength(te, font=fe) + 48), 114), LIMA, 10)
    d = ImageDraw.Draw(im)
    texto_centro_v(d, X + 24, 88, te, fe, ESCURO)
    d.text((X - 6, 250), "Boas festas", font=fonte("Bold", 152), fill=BRANCO, anchor="ls")

    # frases
    f1, f2 = fonte("Bold", 82), fonte("Bold", 90)
    t1, t2 = "A ceia desta noite", "começa no campo."
    y1a, y1b, y2b = 972, 1078, 1196
    caixa(im, (X, y1a, int(X + d.textlength(t1, font=f1) + 54), y1b + 12), ESCURO, 12)
    caixa(im, (X, y1b, int(X + d.textlength(t2, font=f2) + 58), y2b), CREME, 12)
    d = ImageDraw.Draw(im)
    texto_centro_v(d, X + 27, (y1a + y1b) / 2 + 1, t1, f1, BRANCO)
    texto_centro_v(d, X + 27, (y1b + y2b) / 2, t2, f2, ESCURO)

    # apoio e logo
    fa = fonte("Regular", 31)
    d.text((X, 1222), "Boas festas a cada família que planta,", font=fa, fill=BRANCO)
    d.text((X, 1264), "colhe e cuida da terra o ano inteiro.", font=fa, fill=BRANCO)
    lg = Image.open(logo).convert("RGBA")
    lw = 215
    lg = lg.resize((lw, round(lg.height * lw / lg.width)), Image.LANCZOS)
    im.paste(lg, (W - 56 - lw, H - 40 - lg.height), lg)

    im.save(saida, quality=94, subsampling=0)
    print("ok", saida, im.size)


if __name__ == "__main__":
    main(*sys.argv[1:4])
