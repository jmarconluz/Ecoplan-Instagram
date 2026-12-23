"""Realce da ilustração de fundo: mais luz, menos âmbar e mais nitidez (pedido de 23/12/2026)."""
import sys
import numpy as np
import cv2
from PIL import Image


def realce(src, dst, ganho=1.22, gama=0.78, wb=(1.0, 1.05, 1.16), sat=0.94, usm=(1.1, 0.85), claridade=0.14):
    bgr = cv2.imread(src, cv2.IMREAD_COLOR)
    a = bgr[:, :, ::-1].astype(np.float32) / 255.0
    # balanço de branco suave (tira o excesso de âmbar sem esfriar a pele)
    a = a * np.array(wb, np.float32)
    # curva na luminância, preservando a cor: ganho, gama e ombro suave nas altas luzes
    L = 0.2126 * a[:, :, 0] + 0.7152 * a[:, :, 1] + 0.0722 * a[:, :, 2]
    L2 = np.power(np.clip(L * ganho, 0, None), gama)
    L2 = np.where(L2 > 0.82, 0.82 + (1 - np.exp(-(L2 - 0.82) / 0.18)) * 0.18, L2)
    k = L2 / np.maximum(L, 1e-4)
    a = a * k[:, :, None]
    # saturação
    L3 = (0.2126 * a[:, :, 0] + 0.7152 * a[:, :, 1] + 0.0722 * a[:, :, 2])[:, :, None]
    a = L3 + (a - L3) * sat
    a = np.clip(a, 0, 1)
    u8 = (a * 255 + 0.5).astype(np.uint8)
    # claridade (contraste local, raio grande) e nitidez (raio pequeno)
    f = u8.astype(np.float32)
    f = f + (f - cv2.GaussianBlur(f, (0, 0), 28)) * claridade
    f = f + (f - cv2.GaussianBlur(f, (0, 0), usm[0])) * usm[1]
    out = np.clip(f + 0.5, 0, 255).astype(np.uint8)
    Image.fromarray(out).save(dst)
    return out


if __name__ == "__main__":
    realce(sys.argv[1], sys.argv[2])
