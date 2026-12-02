"""Troca o bloco "ou chame no WhatsApp / (77) 99971-4185" das artes de feed
pelo bloco com o fixo primeiro e o WhatsApp depois.

Uso: python3 patch_tel.py entrada.jpg saida.jpg
"""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

F = "/usr/share/fonts/truetype/google-fonts/Poppins-{}.ttf"
LIMA = (183, 222, 71)


def grupos(a, y0, y1, x0, x1, lim=150):
    reg = a[y0:y1, x0:x1]
    on = (reg.min(axis=2) > lim).sum(axis=1)
    rows = [i + y0 for i, v in enumerate(on) if v > 3]
    out, s, p = [], None, None
    for r in rows:
        if s is None:
            s = r
        elif r != p + 1:
            out.append((s, p))
            s = r
        p = r
    if s is not None:
        out.append((s, p))
    return out


def topo_texto(font, txt):
    return font.getbbox(txt)[1]


def main(src, dst, xmax=820, shift=0, size=54, passo=70):
    im = Image.open(src).convert("RGB")
    a = np.asarray(im).astype(np.int16)
    H = a.shape[0]
    gs = grupos(a, int(H * 0.55), int(H * 0.92), 50, xmax)
    alvo = None
    for i in range(len(gs) - 1):
        (l0, l1), (n0, n1) = gs[i], gs[i + 1]
        if 18 <= l1 - l0 <= 45 and 55 <= n1 - n0 <= 95 and 0 <= n0 - l1 <= 25:
            alvo = (l0, l1, n0, n1)
            break
    if not alvo:
        raise SystemExit(f"bloco do telefone não encontrado: {gs}")
    l0, l1, n0, n1 = alvo
    # extensão horizontal do texto
    reg = a[l0:n1 + 1, 50:xmax]
    cols = np.where((reg.min(axis=2) > 150).any(axis=0))[0]
    x0, x1 = 50 + cols.min(), 50 + cols.max()
    # máscara: pixels mais claros que o fundo no retângulo do bloco
    y_a, y_b, x_a, x_b = l0 - 10, n1 + 12, x0 - 10, x1 + 12
    bloco = a[y_a:y_b, x_a:x_b]
    lum = bloco.mean(axis=2)
    fundo = np.median(lum)
    m = np.zeros(a.shape[:2], np.uint8)
    m[y_a:y_b, x_a:x_b] = (lum > fundo + 22).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((7, 7), np.uint8))
    bgr = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)
    lim = cv2.inpaint(bgr, m, 7, cv2.INPAINT_TELEA)
    out = Image.fromarray(cv2.cvtColor(lim, cv2.COLOR_BGR2RGB))
    d = ImageDraw.Draw(out)

    f_lab = ImageFont.truetype(F.format("Medium"), 30)
    f_rot = ImageFont.truetype(F.format("Medium"), 26)
    f_num = ImageFont.truetype(F.format("Bold"), size)
    t = "ou fale com a Ecoplan"
    d.text((x0, l0 - shift - topo_texto(f_lab, t)), t, font=f_lab, fill=(255, 255, 255))
    for k, (rot, num) in enumerate([("Telefone", "(77) 3611-2464"), ("WhatsApp", "(77) 99971-4185")]):
        ytop = n0 + 2 - shift + k * passo
        d.text((x0 + 178, ytop - topo_texto(f_num, num)), num, font=f_num, fill=(255, 255, 255))
        # rótulo centrado na altura dos números
        nb = f_num.getbbox(num)
        alt_num = nb[3] - nb[1]
        rb = f_rot.getbbox(rot)
        alt_rot = rb[3] - rb[1]
        d.text((x0, ytop + (alt_num - alt_rot) / 2 - rb[1]), rot, font=f_rot, fill=LIMA)
    out.save(dst, quality=92)
    print(dst, "bloco", alvo, "x", x0, x1, "fim", n0 + 2 - shift + passo + size)


if __name__ == "__main__":
    extra = [int(v) for v in sys.argv[3:]]
    main(sys.argv[1], sys.argv[2], 820, *extra)
