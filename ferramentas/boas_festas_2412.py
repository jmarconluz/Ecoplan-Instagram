"""Boas festas (24/12/2026): três artes sem pessoas, com árvore de Natal ligada ao campo.
Pedido do dono da conta em 23/12/2026: "vamos tirar essas pessoas da arte; me apresente outro tipo
de arte, talvez com árvore de Natal fica melhor". Tudo desenhado por código.

Uso: python3 opcoes.py logo.png pasta_de_saida
"""
import math, random, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, S = 1080, 1350, 3
F = "/usr/share/fonts/truetype/google-fonts/Poppins-{}.ttf"
LIMA, ESCURO, CREME, BRANCO = (183, 222, 71), (5, 38, 22), (245, 246, 237), (255, 255, 255)
FUNDO = (9, 33, 20)
OURO = (244, 200, 82)
X = 60


def fonte(p, t):
    return ImageFont.truetype(F.format(p), t)


def s(v):
    return int(round(v * S))


def P(pts):
    return [(x * S, y * S) for x, y in pts]


def camada():
    return Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))


def degrade(c0, c1, y0=0, y1=H):
    y = np.clip((np.arange(H * S) / S - y0) / float(y1 - y0), 0, 1)[:, None, None]
    a = np.array(c0, np.float32) * (1 - y) + np.array(c1, np.float32) * y
    return Image.fromarray(np.repeat(a, W * S, axis=1).astype(np.uint8)).convert("RGBA")


def brilho(base, cx, cy, r, cor, forca=1.0):
    """Luz suave e redonda somada à base."""
    m = Image.new("L", (W * S // 4, H * S // 4), 0)
    q = S / 4.0
    ImageDraw.Draw(m).ellipse(((cx - r * 0.55) * q, (cy - r * 0.55) * q, (cx + r * 0.55) * q, (cy + r * 0.55) * q), fill=int(255 * min(forca, 1)))
    m = m.filter(ImageFilter.GaussianBlur(r * q * 0.33)).resize((W * S, H * S), Image.BILINEAR)
    base.alpha_composite(Image.merge("RGBA", [Image.new("L", m.size, c) for c in cor] + [m]))


def estrela(d, cx, cy, R, r, cor, pontas=5, rot=-90):
    pts = []
    for k in range(pontas * 2):
        a = math.radians(rot + k * 180.0 / pontas)
        rr = R if k % 2 == 0 else r
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(P(pts), fill=cor)


def faisca(d, cx, cy, R, cor):
    estrela(d, cx, cy, R, R * 0.18, cor, pontas=4)


def faiscas(base, lista, cor=(240, 214, 130)):
    l = camada(); d = ImageDraw.Draw(l)
    for cx, cy, R, a in lista:
        faisca(d, cx, cy, R, cor + (a,))
    base.alpha_composite(l)


def reduzir(im):
    return im.convert("RGB").resize((W, H), Image.LANCZOS)


# ------------------------------------------------------------------ moldura
def caixa(im, box, cor, raio, K=4):
    x0, y0, x1, y1 = box
    m = Image.new("L", ((x1 - x0) * K, (y1 - y0) * K), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, (x1 - x0) * K - 1, (y1 - y0) * K - 1), radius=raio * K, fill=255)
    im.paste(Image.new("RGB", (x1 - x0, y1 - y0), cor), (x0, y0), m.resize((x1 - x0, y1 - y0), Image.LANCZOS))


def tcv(d, x, yc, txt, f, cor):
    b = f.getbbox("H")
    d.text((x, yc - (b[1] + b[3]) / 2), txt, font=f, fill=cor)


def moldura(im, logo, apagar=None):
    """Etiqueta, título, frases, apoio e logo. `apagar`=(y0,y1): a ilustração some no verde entre y0 e y1."""
    if apagar:
        a = np.asarray(im).astype(np.float32)
        t = np.clip((np.arange(H) - apagar[0]) / float(apagar[1] - apagar[0]), 0, 1)
        t = (t * t * (3 - 2 * t))[:, None, None]
        im = Image.fromarray((a * (1 - t) + np.array(FUNDO, np.float32) * t + 0.5).astype(np.uint8))
    d = ImageDraw.Draw(im)
    fe = fonte("Bold", 27); te = "VÉSPERA DE NATAL"
    caixa(im, (X, 84, int(X + d.textlength(te, font=fe) + 48), 136), LIMA, 10)
    d = ImageDraw.Draw(im)
    tcv(d, X + 24, 110, te, fe, ESCURO)
    d.text((X - 6, 278), "Boas festas", font=fonte("Bold", 152), fill=BRANCO, anchor="ls")
    f1, f2 = fonte("Bold", 82), fonte("Bold", 90)
    t1, t2 = "A ceia desta noite", "começa no campo."
    y1a, y1b, y2b = 972, 1078, 1196
    caixa(im, (X, y1a, int(X + d.textlength(t1, font=f1) + 54), y1b + 12), ESCURO, 12)
    caixa(im, (X, y1b, int(X + d.textlength(t2, font=f2) + 58), y2b), CREME, 12)
    d = ImageDraw.Draw(im)
    tcv(d, X + 27, (y1a + y1b) / 2 + 1, t1, f1, BRANCO)
    tcv(d, X + 27, (y1b + y2b) / 2, t2, f2, ESCURO)
    fa = fonte("Regular", 31)
    d.text((X, 1222), "Boas festas a cada família que planta,", font=fa, fill=BRANCO)
    d.text((X, 1264), "colhe e cuida da terra o ano inteiro.", font=fa, fill=BRANCO)
    lg = Image.open(logo).convert("RGBA"); lw = 215
    lg = lg.resize((lw, round(lg.height * lw / lg.width)), Image.LANCZOS)
    im.paste(lg, (W - 56 - lw, H - 40 - lg.height), lg)
    return im


# ------------------------------------------------------------------ A: árvore de pivôs, vista de cima
def arte_pivos():
    random.seed(7)
    base = degrade((6, 27, 18), (10, 37, 23))
    brilho(base, 540, 660, 560, (26, 92, 52), 0.55)
    # talhões bem discretos ao fundo
    l = camada(); d = ImageDraw.Draw(l)
    for gx in range(-40, W + 120, 180):
        d.line(P([(gx, 300), (gx + 60, 960)]), fill=(255, 255, 255, 9), width=s(1.2))
    for gy in range(330, 960, 150):
        d.line(P([(0, gy), (W, gy + 24)]), fill=(255, 255, 255, 9), width=s(1.2))
    base.alpha_composite(l)

    D, G = 132, 13
    passo = D + G
    rowh = passo * math.sqrt(3) / 2
    y0 = 478
    verdes = [(140, 198, 63), (62, 155, 63), (91, 177, 67), (47, 125, 58), (127, 191, 63), (38, 108, 52), (104, 184, 70)]
    ouro, terra = (214, 172, 66), (176, 84, 44)
    cores = [verdes[0],
             verdes[1], ouro,
             terra, verdes[2], verdes[3],
             verdes[4], verdes[5], ouro, verdes[6]]
    setores = {4: (verdes[0], 200, 320), 7: (verdes[2], 20, 150), 1: (verdes[5], 250, 20), 9: (verdes[1], 100, 190), 0: (verdes[6], 300, 60), 6: (verdes[1], 150, 260)}
    sombra = camada(); ds = ImageDraw.Draw(sombra)
    arv = camada(); d = ImageDraw.Draw(arv)
    k = 0
    for r in range(4):
        for i in range(r + 1):
            cx = 540 + (i - r / 2.0) * passo
            cy = y0 + r * rowh
            R = D / 2.0
            ds.ellipse(P([(cx - R + 5, cy - R + 9), (cx + R + 5, cy + R + 9)]), fill=(0, 0, 0, 120))
            cor = cores[k]
            d.ellipse(P([(cx - R, cy - R), (cx + R, cy + R)]), fill=cor + (255,))
            if k in setores:
                c2, a0, a1 = setores[k]
                d.pieslice(P([(cx - R, cy - R), (cx + R, cy + R)]), a0, a1, fill=c2 + (255,))
            esc = tuple(int(c * 0.72) for c in cor)
            for rr in (0.34, 0.56, 0.78):      # rastros das rodas
                d.ellipse(P([(cx - R * rr, cy - R * rr), (cx + R * rr, cy + R * rr)]), outline=esc + (70,), width=s(1.1))
            d.ellipse(P([(cx - R, cy - R), (cx + R, cy + R)]), outline=(6, 30, 18, 190), width=s(2))
            ang = math.radians(random.choice([20, 65, 130, 200, 250, 310]) + random.uniform(-12, 12))
            d.line(P([(cx, cy), (cx + (R - 3) * math.cos(ang), cy + (R - 3) * math.sin(ang))]), fill=(250, 248, 235, 235), width=s(2.6))
            d.ellipse(P([(cx - 4.5, cy - 4.5), (cx + 4.5, cy + 4.5)]), fill=(250, 248, 235, 255))
            k += 1
    base.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(s(7))))
    # tronco: um talhão de terra com linhas de plantio
    ty0 = y0 + 3 * rowh + D / 2 + 8
    l2 = camada(); d2 = ImageDraw.Draw(l2)
    d2.rounded_rectangle(P([(540 - 36, ty0), (540 + 36, ty0 + 46)]), radius=s(6), fill=(132, 84, 46, 255))
    for xx in range(-26, 27, 13):
        d2.line(P([(540 + xx, ty0 + 6), (540 + xx, ty0 + 40)]), fill=(98, 60, 32, 255), width=s(2))
    base.alpha_composite(l2)
    base.alpha_composite(arv)
    # estrela
    ey = y0 - D / 2 - 46
    brilho(base, 540, ey, 150, OURO, 0.75)
    l3 = camada(); d3 = ImageDraw.Draw(l3)
    estrela(d3, 540, ey, 43, 18, OURO + (255,))
    estrela(d3, 540, ey, 22, 9, (255, 236, 170, 255))
    base.alpha_composite(l3)
    faiscas(base, [(170, 430, 15, 210), (905, 470, 18, 220), (120, 700, 11, 170), (955, 760, 13, 190), (250, 880, 10, 150),
                   (845, 905, 11, 160), (300, 390, 8, 140), (790, 350, 9, 150)])
    return reduzir(base)


# ------------------------------------------------------------------ B: árvore iluminada na lavoura, à noite
def arte_lavoura():
    random.seed(11)
    HZ = 668
    base = degrade((5, 24, 34), (12, 50, 52), 0, HZ)
    l = camada(); d = ImageDraw.Draw(l)
    for _ in range(95):      # estrelas
        x, y = random.uniform(0, W), random.uniform(0, HZ - 60)
        r = random.choice([0.9, 1.1, 1.4, 1.9]); a = random.randint(90, 230)
        d.ellipse(P([(x - r, y - r), (x + r, y + r)]), fill=(235, 240, 225, a))
    base.alpha_composite(l)
    faiscas(base, [(120, 420, 10, 200), (965, 392, 12, 210), (860, 560, 8, 170), (215, 575, 7, 160)], cor=(236, 240, 228))
    # campo com linhas de plantio em perspectiva
    c = camada(); d = ImageDraw.Draw(c)
    d.rectangle(P([(0, HZ), (W, H)]), fill=(16, 62, 36, 255))
    vx, vy = 540, HZ
    n = 30
    for i in range(-n, n):
        xa, xb = vx + i * 150, vx + (i + 0.5) * 150
        d.polygon(P([(vx, vy), (xa, H + 60), (xb, H + 60)]), fill=(27, 92, 48, 255) if i % 2 == 0 else (20, 74, 41, 255))
    # mata ao longe e silos
    for x in range(-20, W + 40, 34):
        hh = random.uniform(9, 20)
        d.ellipse(P([(x - 26, HZ - hh), (x + 26, HZ + hh * 0.7)]), fill=(8, 36, 30, 255))
    d.rectangle(P([(0, HZ), (W, HZ + 7)]), fill=(8, 36, 30, 255))
    sx = 150
    for k, (dx, hh, ww) in enumerate([(0, 82, 46), (52, 100, 50), (108, 74, 44)]):
        x0 = sx + dx
        d.rectangle(P([(x0, HZ - hh), (x0 + ww, HZ + 4)]), fill=(36, 88, 84, 255))
        d.rectangle(P([(x0, HZ - hh), (x0 + ww * 0.34, HZ + 4)]), fill=(52, 110, 102, 255))
        d.polygon(P([(x0 - 3, HZ - hh), (x0 + ww / 2, HZ - hh - 17), (x0 + ww + 3, HZ - hh)]), fill=(44, 100, 94, 255))
        for yy in range(int(HZ - hh + 14), HZ, 15):
            d.line(P([(x0 + 1, yy), (x0 + ww - 1, yy)]), fill=(24, 68, 66, 255), width=s(1.5))
    base.alpha_composite(c)
    for dx in (23, 77, 130):     # luzinhas dos silos
        brilho(base, sx + dx, HZ - 30, 16, (255, 214, 120), 0.85)
    # luz no chão, embaixo da árvore
    brilho(base, 540, 930, 420, (240, 196, 96), 0.5)
    # árvore: camadas com borda em pontas
    t = camada(); d = ImageDraw.Draw(t)
    topo, pe = 372, 908
    d.rounded_rectangle(P([(540 - 20, pe - 14), (540 + 20, pe + 34)]), radius=s(4), fill=(92, 58, 34, 255))
    niveis = [(pe, 208, (19, 92, 48)), (pe - 118, 172, (26, 108, 54)), (pe - 232, 136, (34, 124, 60)), (pe - 338, 100, (44, 140, 66))]
    for yb, mw, cor in niveis:
        ya = max(topo, yb - 205)
        pts = [(540, ya)]
        nd = 7
        for j in range(nd + 1):                       # borda de baixo em pontas, da direita para a esquerda
            xx = 540 + mw - j * (2 * mw / nd)
            pts.append((xx, yb if j % 1 == 0 else yb))
            if j < nd:
                pts.append((xx - mw / nd, yb - 22))
        d.polygon(P(pts), fill=cor + (255,))
        d.polygon(P([(540, ya), (540 + mw, yb), (540 + mw - mw / nd, yb - 22), (540, yb - 22)]), fill=tuple(int(c * 0.86) for c in cor) + (255,))
    base.alpha_composite(t)
    # festões de luz e bolas
    g = camada(); d = ImageDraw.Draw(g)
    luzes = []
    for yb, mw, cor in niveis:
        for j in range(9):
            u = j / 8.0
            xx = 540 - mw * 0.82 + u * mw * 1.64
            yy = yb - 58 + 30 * math.sin(math.pi * u)
            luzes.append((xx, yy))
    for xx, yy in luzes:
        d.ellipse(P([(xx - 5, yy - 5), (xx + 5, yy + 5)]), fill=(255, 226, 150, 255))
    for xx, yy, cor in [(470, 820, (196, 62, 46)), (600, 838, (244, 200, 82)), (520, 700, (244, 200, 82)), (585, 712, (196, 62, 46)),
                        (505, 598, (196, 62, 46)), (566, 600, (244, 200, 82)), (392, 846, (244, 200, 82)), (676, 822, (196, 62, 46)),
                        (540, 500, (244, 200, 82))]:
        d.ellipse(P([(xx - 11, yy - 11), (xx + 11, yy + 11)]), fill=cor + (255,))
        d.ellipse(P([(xx - 6, yy - 7), (xx - 1, yy - 2)]), fill=(255, 255, 255, 120))
    for xx, yy in luzes:
        brilho(base, xx, yy, 34, (255, 214, 120), 0.75)
    base.alpha_composite(g)
    brilho(base, 540, topo - 6, 190, OURO, 0.8)
    e = camada(); d = ImageDraw.Draw(e)
    estrela(d, 540, topo - 8, 44, 18, OURO + (255,))
    estrela(d, 540, topo - 8, 22, 9, (255, 236, 170, 255))
    base.alpha_composite(e)
    return reduzir(base)


# ------------------------------------------------------------------ C: árvore de folhas, bem limpa
def folha(d, cx, cy, L, Wd, ang, cor, nerv):
    """Folha em forma de amêndoa: ponta em (cx, cy) + L na direção ang (graus), base em (cx, cy)."""
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a); px, py = -uy, ux
    esq, dir_ = [], []
    for k in range(0, 41):
        u = k / 40.0
        w = Wd * (math.sin(math.pi * u) ** 0.85) * (1 - 0.28 * u)
        bx, by = cx + ux * L * u, cy + uy * L * u
        esq.append((bx + px * w, by + py * w)); dir_.append((bx - px * w, by - py * w))
    d.polygon(P(esq + dir_[::-1]), fill=cor + (255,))
    d.polygon(P(esq + [(cx + ux * L * u, cy + uy * L * u) for u in (1.0, 0.5, 0.0)]), fill=tuple(min(255, int(c * 1.13)) for c in cor) + (255,))
    d.line(P([(cx + ux * L * 0.04, cy + uy * L * 0.04), (cx + ux * L * 0.93, cy + uy * L * 0.93)]), fill=nerv + (255,), width=s(2.2))
    for u in (0.3, 0.5, 0.7):
        bx, by = cx + ux * L * u, cy + uy * L * u
        for sgn in (1, -1):
            w = Wd * (math.sin(math.pi * (u + 0.14)) ** 0.85) * 0.62
            d.line(P([(bx, by), (bx + ux * L * 0.14 + sgn * px * w, by + uy * L * 0.14 + sgn * py * w)]), fill=nerv + (200,), width=s(1.3))


def arte_folhas():
    base = degrade((6, 27, 18), (10, 37, 23))
    brilho(base, 540, 650, 600, (24, 86, 50), 0.55)
    # curvas de nível finas
    l = camada(); d = ImageDraw.Draw(l)
    for k in range(7):
        pts = []
        for x in range(-20, W + 40, 20):
            pts.append((x, 380 + k * 92 + 26 * math.sin(x / 190.0 + k * 0.9) + 12 * math.sin(x / 71.0 + k)))
        d.line(P(pts), fill=(255, 255, 255, 10), width=s(1.3))
    base.alpha_composite(l)
    t = camada(); d = ImageDraw.Draw(t)
    verdes = [(151, 204, 66), (100, 178, 66), (62, 150, 62), (42, 124, 58), (30, 104, 52)]
    topo = 404
    # haste
    d.line(P([(540, topo + 10), (540, 936)]), fill=(92, 58, 34, 255), width=s(9))
    camadas = [(4, 874, 196, 76), (3, 760, 172, 70), (2, 650, 146, 62), (1, 548, 118, 54), (0, 456, 92, 46)]
    for idx, yb, L, Wd in camadas:
        cor = verdes[4 - idx] if idx < 5 else verdes[0]
        nerv = tuple(min(255, int(c * 1.45)) for c in cor)
        for ang in (152, 28):                       # um par de folhas, para fora e para baixo
            folha(d, 540, yb - 60, L, Wd, ang, cor, nerv)
        folha(d, 540, yb - 66, L * 0.5, Wd * 0.62, 90, tuple(min(255, int(c * 1.08)) for c in cor), nerv)
    folha(d, 540, topo + 78, 74, 34, -90, verdes[0], (214, 240, 150))
    base.alpha_composite(t)
    # luzinhas
    pts = [(398, 838), (682, 838), (455, 728), (628, 724), (452, 606), (630, 610), (486, 506), (596, 506), (540, 792), (540, 676)]
    for xx, yy in pts:
        brilho(base, xx, yy, 40, (255, 214, 120), 0.8)
    g = camada(); d = ImageDraw.Draw(g)
    for xx, yy in pts:
        d.ellipse(P([(xx - 6.5, yy - 6.5), (xx + 6.5, yy + 6.5)]), fill=(255, 228, 150, 255))
    base.alpha_composite(g)
    brilho(base, 540, topo - 36, 170, OURO, 0.75)
    e = camada(); d = ImageDraw.Draw(e)
    estrela(d, 540, topo - 38, 42, 17, OURO + (255,))
    estrela(d, 540, topo - 38, 21, 8.5, (255, 236, 170, 255))
    base.alpha_composite(e)
    faiscas(base, [(180, 450, 14, 200), (900, 500, 17, 215), (130, 720, 10, 160), (950, 770, 12, 180), (265, 890, 9, 150), (830, 900, 10, 150)])
    return reduzir(base)


if __name__ == "__main__":
    logo, saida = sys.argv[1], sys.argv[2]
    os.makedirs(saida, exist_ok=True)
    quais = sys.argv[3:] or ["pivos", "lavoura", "folhas"]
    for nome, fn, apagar in (("pivos", arte_pivos, None), ("lavoura", arte_lavoura, (905, 985)), ("folhas", arte_folhas, None)):
        if nome in quais:
            im = moldura(fn(), logo, apagar)
            im.save(os.path.join(saida, f"boas-festas-{nome}.jpg"), quality=94, subsampling=0)
            print("ok", nome)
