"""Troca o contato dos Stories e do comunicado de recesso: fixo primeiro, WhatsApp depois."""
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = "/home/claude/ecoplan-instagram/"
OUT = "/home/claude/patched/"
F = "/usr/share/fonts/truetype/google-fonts/Poppins-{}.ttf"
LIMA = (183, 222, 71)
BRANCO = (255, 255, 255)
TEL = ("Telefone ", "(77) 3611-2464")
ZAP = ("WhatsApp ", "(77) 99971-4185")


def fonte(peso, tam):
    return ImageFont.truetype(F.format(peso), tam)


def apagar(im, box, claro=True, delta=12):
    """Inpaint do texto dentro de box (x0, y0, x1, y1)."""
    a = np.asarray(im).astype(np.int16)
    x0, y0, x1, y1 = box
    lum = a[y0:y1, x0:x1].mean(axis=2)
    fundo = np.median(lum)
    m = np.zeros(a.shape[:2], np.uint8)
    sel = (lum > fundo + delta) if claro else (lum < fundo - delta)
    m[y0:y1, x0:x1] = sel.astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    bgr = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)
    res = cv2.inpaint(bgr, m, 7, cv2.INPAINT_TELEA)
    return Image.fromarray(cv2.cvtColor(res, cv2.COLOR_BGR2RGB))


def linha(d, x, ytop, partes):
    """partes: [(texto, fonte, cor)]; ytop = topo visual do texto."""
    for txt, f, cor in partes:
        bb = f.getbbox(txt)
        d.text((x, ytop - f.getbbox("Ag(")[1]), txt, font=f, fill=cor)
        x += f.getlength(txt)
    return x


def chip(src, dst, topo, esq, primeira, dir_min, tam=32, passo=48, pad=(18, 12)):
    im = Image.open(R + src).convert("RGB")
    d = ImageDraw.Draw(im)
    fb = fonte("Bold", tam)
    linhas = [[(primeira, fb, BRANCO)],
              [(TEL[0], fb, BRANCO), (TEL[1], fb, LIMA)],
              [(ZAP[0], fb, BRANCO), (ZAP[1], fb, LIMA)]]
    larg = max(sum(f.getlength(t) for t, f, _ in l) for l in linhas)
    alt_txt = fb.getbbox("Ag(")[3] - fb.getbbox("Ag(")[1]
    h = pad[1] * 2 + passo * 2 + alt_txt
    d.rounded_rectangle((esq, topo, max(esq + larg + pad[0] * 2, dir_min), topo + h), radius=6, fill=(13, 62, 44))
    for k, l in enumerate(linhas):
        linha(d, esq + pad[0], topo + pad[1] + k * passo, l)
    im.save(OUT + dst, quality=92)
    print(dst, "chip até", topo + h)


def texto_livre(src, dst, box, x, ytop, linhas, claro=True, passo=48):
    im = apagar(Image.open(R + src).convert("RGB"), box, claro)
    d = ImageDraw.Draw(im)
    for k, l in enumerate(linhas):
        linha(d, x, ytop + k * passo, l)
    im.save(OUT + dst, quality=92)
    print(dst, "fim", ytop + len(linhas) * passo)


if __name__ == "__main__":
    chip("2026/12/2026-12-11_topografia/story.jpg", "topografia-story.jpg", 1230, 64,
         "Vai irrigar ou abrir estrada?", 848)
    chip("2026/12/2026-12-17_matricula/story.jpg", "matricula-story.jpg", 1335, 65,
         "A Ecoplan acompanha cada etapa:", 983)
    fb33 = fonte("Bold", 33)
    texto_livre("2026/12/2026-12-29_institucional/story.jpg", "institucional-story.jpg",
                (70, 1436, 800, 1494), 81, 1450,
                [[("Comece por um contato:", fb33, BRANCO)],
                 [(TEL[0], fb33, BRANCO), (TEL[1], fb33, LIMA)],
                 [(ZAP[0], fb33, BRANCO), (ZAP[1], fb33, LIMA)]], passo=50)
    fb29 = fonte("Bold", 29)
    texto_livre("2026/12/2026-12-18_recesso-fim-de-ano/story.jpg", "recesso-story.jpg",
                (55, 1350, 480, 1400), 65, 1361,
                [[(TEL[0], fb29, BRANCO), (TEL[1], fb29, LIMA)],
                 [(ZAP[0], fb29, BRANCO), (ZAP[1], fb29, LIMA)]], passo=44)
    fm, fbd = fonte("Medium", 29), fonte("Bold", 29)
    cinza, verde = (58, 88, 72), (13, 62, 43)
    texto_livre("2026/12/2026-12-18_recesso-fim-de-ano/arte.jpg", "recesso-arte.jpg",
                (55, 1208, 480, 1262), 65, 1196,
                [[("Telefone ", fm, cinza), (TEL[1], fbd, verde)],
                 [("WhatsApp ", fm, cinza), (ZAP[1], fbd, verde)]], claro=False, passo=42)
