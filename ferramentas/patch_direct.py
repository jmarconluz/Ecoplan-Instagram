"""Troca o bloco de contato do cartão final do Reel de due diligence (23/12/2026):
sai "Comente HISTÓRICO / ou chame no WhatsApp (77) 99971-4185" e entra
"Fale com a Ecoplan pelo DIRECT / ou pelo link do perfil." (regra de 10/12/2026: arte sem telefone).

Uso: python3 patch_direct.py entrada.mp4 saida.mp4 [--previa previa.png]
Fonte: Poppins (SemiBold no rótulo; se o arquivo Poppins-SemiBold.ttf não estiver ao lado do script nem no sistema, usa a Medium).
"""
import subprocess, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

F = "/usr/share/fonts/truetype/google-fonts/Poppins-{}.ttf"
W, H, FPS = 1080, 1920, 30
LIMA, ESCURO, BRANCO, NOTA = (183, 222, 71), (10, 58, 38), (255, 255, 255), (200, 212, 205)
Y0, Y1 = 836, 1262            # faixa do bloco antigo (abaixo do título)
N_PLACA = 396                 # quadro com o fundo estável e a faixa ainda vazia
N_TROCA = 400                 # a partir daqui a faixa vem da placa limpa
N_BLOCO, N_NOTA, DUR = 404, 413, 9   # entrada do bloco e da nota (quadros)


def fonte(p, t):
    import os
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"Poppins-{p}.ttf")
    if os.path.exists(local):
        return ImageFont.truetype(local, t)
    if not os.path.exists(F.format(p)) and p == "SemiBold":   # sem a SemiBold por perto, usa a Medium
        p = "Medium"
    return ImageFont.truetype(F.format(p), t)


def camadas():
    bloco = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(bloco)
    fl, fc, f2 = fonte("SemiBold", 38), fonte("Bold", 60), fonte("Medium", 34)
    rot = "Fale com a Ecoplan pelo"
    cy = 908                                   # centro da linha (igual ao chip antigo: 862 a 954)
    lb = fl.getbbox(rot)
    d.text((66 - lb[0], cy - (lb[1] + lb[3]) / 2 + 1), rot, font=fl, fill=BRANCO)
    x0 = 66 + (lb[2] - lb[0]) + 26
    cb = fc.getbbox("DIRECT")
    cw = (cb[2] - cb[0]) + 72
    S = 4                                      # chip com borda suave
    chip = Image.new("L", (cw * S, 92 * S), 0)
    ImageDraw.Draw(chip).rounded_rectangle((0, 0, cw * S - 1, 92 * S - 1), radius=14 * S, fill=255)
    chip = chip.resize((cw, 92), Image.LANCZOS)
    bloco.paste(Image.new("RGBA", (cw, 92), LIMA + (255,)), (x0, 862), chip)
    d.text((x0 + 36 - cb[0], cy - (cb[1] + cb[3]) / 2), "DIRECT", font=fc, fill=ESCURO)
    d.text((66, 1004), "ou pelo link do perfil.", font=f2, fill=BRANCO)
    nota = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(nota).text((66, 1084), "Ilustração. Lei nº 12.651/2012, art. 2º, § 2º.", font=fonte("Regular", 24), fill=NOTA)
    direita = x0 + cw
    return bloco, nota, direita


def compor(reg, lay, alfa):
    """reg: faixa RGB uint8 (Y0:Y1); lay: camada RGBA; alfa 0..1."""
    if alfa <= 0:
        return reg
    l = np.asarray(lay)[Y0:Y1]
    a = (l[:, :, 3:4].astype(np.float32) / 255.0) * alfa
    return (reg.astype(np.float32) * (1 - a) + l[:, :, :3].astype(np.float32) * a + 0.5).astype(np.uint8)


def main(src, dst, previa=None):
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-sws_flags", "accurate_rnd+full_chroma_int+full_chroma_inp+bicubic", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    frames = []
    n = W * H * 3
    while True:
        b = dec.stdout.read(n)
        if len(b) < n:
            break
        frames.append(np.frombuffer(b, np.uint8).reshape(H, W, 3))
    dec.wait()
    print("quadros lidos:", len(frames))
    placa = frames[N_PLACA][Y0:Y1].copy()
    assert (placa.max(axis=2) > 120).sum() == 0, "a faixa da placa não está limpa"
    bloco, nota, direita = camadas()
    print("borda direita do chip:", direita)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-i", src, "-map", "0:v:0", "-map", "1:a:0?", "-c:a", "copy",
                            "-sws_flags", "accurate_rnd+full_chroma_int+full_chroma_inp+bicubic", "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "21", "-pix_fmt", "yuv420p",
                            "-colorspace", "bt470bg", "-color_range", "tv", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
    ultimo = None
    for i, f in enumerate(frames):
        if i >= N_TROCA:
            f = f.copy()
            reg = placa.copy()
            reg = compor(reg, bloco, min(1.0, max(0.0, (i - N_BLOCO) / DUR)))
            reg = compor(reg, nota, min(1.0, max(0.0, (i - N_NOTA) / DUR)))
            f[Y0:Y1] = reg
            ultimo = f
        enc.stdin.write(f.tobytes())
    enc.stdin.close()
    enc.wait()
    if previa:
        Image.fromarray(ultimo).save(previa)
    print("ok", dst)


if __name__ == "__main__":
    a = sys.argv[1:]
    p = a[a.index("--previa") + 1] if "--previa" in a else None
    main(a[0], a[1], p)
