"""Troca o bloco do telefone no cartão final de um Reel: fixo primeiro, WhatsApp depois.

Uso: python3 patch_reel.py entrada.mp4 saida.mp4 label_top y_fim "nota 1" ["nota 2"]
"""
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

F = "/usr/share/fonts/truetype/google-fonts/Poppins-{}.ttf"
LIMA = (183, 222, 71, 255)
BRANCO = (255, 255, 255, 255)
NOTA = (200, 212, 205, 255)
X0, X1 = 40, 900


def fonte(p, t):
    return ImageFont.truetype(F.format(p), t)


def topo(f):
    return f.getbbox("Ag(")[1]


def camada(W, H, lt, notas):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    fl, fr, fn, fno = fonte("Medium", 34), fonte("Medium", 30), fonte("Bold", 64), fonte("Regular", 24)
    d.text((65, lt - topo(fl)), "ou fale com a Ecoplan", font=fl, fill=BRANCO)
    y = lt + 56
    for rot, num in [("Telefone", "(77) 3611-2464"), ("WhatsApp", "(77) 99971-4185")]:
        nb = fn.getbbox(num)
        d.text((65 + 205, y - nb[1]), num, font=fn, fill=BRANCO)
        rb = fr.getbbox(rot)
        d.text((65, y + ((nb[3] - nb[1]) - (rb[3] - rb[1])) / 2 - rb[1]), rot, font=fr, fill=LIMA)
        y += 82
    y += 14
    for n in notas:
        d.text((65, y - topo(fno)), n, font=fno, fill=NOTA)
        y += 35
    return np.asarray(lay).astype(np.float32), y


def main(src, dst, lt, yfim, notas):
    cap = cv2.VideoCapture(src)
    fps = cap.get(cv2.CAP_PROP_FPS)
    frames = []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        frames.append(fr)
    H, W = frames[0].shape[:2]
    y0 = lt - 16
    fim = frames[-1]
    reg = fim[y0:yfim, X0:X1].astype(np.int16)
    lum = reg.mean(axis=2)
    bg = np.median(lum)
    texto = (lum > bg + 12).astype(np.uint8) * 255
    m = np.zeros((H, W), np.uint8)
    m[y0:yfim, X0:X1] = cv2.dilate(texto, np.ones((9, 9), np.uint8))
    limpo = cv2.inpaint(fim, m, 7, cv2.INPAINT_TELEA)
    lay, yult = camada(W, H, lt, notas)
    if yult > yfim:
        raise SystemExit(f"texto passa de y_fim: {yult}")
    rgb, al = lay[..., :3][..., ::-1], lay[..., 3:] / 255.0  # para BGR

    fundo_ok = (m[y0:yfim, X0:X1] == 0)
    e_bg = np.clip(limpo[y0:yfim, X0:X1].astype(np.int16).mean(axis=2) - bg, 0, None).sum()
    e_fim = np.clip(lum - bg, 0, None).sum() - e_bg
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
                          "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-i", src,
                          "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", "-shortest", dst],
                         stdin=subprocess.PIPE)
    inicio = None
    for i, fr in enumerate(frames):
        r = fr[y0:yfim, X0:X1].astype(np.int16)
        dif = np.abs(r - limpo[y0:yfim, X0:X1].astype(np.int16)).mean(axis=2)[fundo_ok].mean()
        if inicio is None and dif < 3.0:
            inicio = i
        out = fr
        if inicio is not None:
            l = r.mean(axis=2)
            a = float(np.clip((np.clip(l - bg, 0, None).sum() - e_bg) / e_fim, 0, 1))
            a = 0.0 if a < 0.04 else a
            if a == 0.0:
                p.stdin.write(fr.tobytes())
                continue
            out = fr.copy()
            out[y0:yfim, X0:X1] = limpo[y0:yfim, X0:X1]
            base = out.astype(np.float32)
            k = al * a
            out = (base * (1 - k) + rgb * k).astype(np.uint8)
        p.stdin.write(out.tobytes())
    p.stdin.close()
    p.wait()
    print(dst, "quadros", len(frames), "troca a partir de", inicio, f"({inicio / fps:.2f} s)")
    cv2.imwrite(dst.replace(".mp4", "_final.jpg"), out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5:])
