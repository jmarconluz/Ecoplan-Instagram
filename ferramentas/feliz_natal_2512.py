"""Arte do feed e do Google de Feliz Natal (25/12/2026), refeita em 23/12/2026 com a família variada.

Só a família muda. A imagem do Canva (canva-v2312.png) é a arte de 27/11 regerada com sete pessoas
diferentes entre si; como ela sai menos nítida e com textos e logo redesenhados, aqui só o trecho
das pessoas é aproveitado e encaixado sobre a arte aprovada (arte.jpg), com borda suave. Textos,
logomarca e cenário continuam sendo os da peça de 27/11. A versão do Google (google.jpg) recebe o
mesmo trecho, na escala e na posição do cartão da ilustração.

Uso: python3 feliz_natal_2512.py PASTA
PASTA contém arte.jpg, canva-v2312.png e google.jpg; saem arte-v2312.jpg e google-v2312.jpg.
"""
import sys
import cv2
import numpy as np

W, H = 1080, 1350


def nitidez(img, sigma, forca):
    borrada = cv2.GaussianBlur(img, (0, 0), sigma)
    return cv2.addWeighted(img, 1 + forca, borrada, -forca, 0)


def compor_feed(o, g):
    """Devolve a arte nova e a máscara suave do trecho trocado."""
    # 1) alinhamento fino (translação) pela casa e pela árvore de Natal
    go = cv2.cvtColor(o, cv2.COLOR_BGR2GRAY).astype(np.float32)

    def erro(dx, dy, caixa):
        gt = cv2.warpAffine(g, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H),
                            flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        x0, y0, x1, y1 = caixa
        a = cv2.GaussianBlur(go[y0:y1, x0:x1], (0, 0), 1.5)
        b = cv2.GaussianBlur(cv2.cvtColor(gt, cv2.COLOR_BGR2GRAY).astype(np.float32)[y0:y1, x0:x1], (0, 0), 1.5)
        return np.abs(a - b).mean()

    casa, arvore = (700, 360, 1076, 620), (940, 560, 1076, 1010)
    _, dx, dy = min((erro(dx, dy, casa) + erro(dx, dy, arvore), dx, dy)
                    for dx in np.arange(-3, 3.01, 0.5) for dy in np.arange(-3, 3.01, 0.5))
    g = cv2.warpAffine(g, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H),
                       flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

    # 2) área permitida, longe dos textos e do rodapé
    area = np.zeros((H, W), np.uint8)
    area[605:660, 560:985] = 1
    area[660:735, 448:985] = 1
    area[735:1204, 400:985] = 1

    # 3) máscara das pessoas, pela diferença entre as duas artes
    ob = cv2.GaussianBlur(o, (0, 0), 2.5).astype(np.int16)
    gb = cv2.GaussianBlur(g, (0, 0), 2.5).astype(np.int16)
    d = np.abs(ob - gb).sum(axis=2)
    m = ((d > 38) & (area > 0)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
    contornos, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    m[:] = 0
    cv2.drawContours(m, [c for c in contornos if cv2.contourArea(c) > 3000], -1, 1, -1)
    for _ in range(2):  # fecha as reentrâncias, por coluna e por linha
        for x in np.where(m.any(axis=0))[0]:
            ys = np.where(m[:, x])[0]
            m[ys[0]:ys[-1] + 1, x] = 1
        for y in np.where(m.any(axis=1))[0]:
            xs = np.where(m[y])[0]
            m[y, xs[0]:xs[-1] + 1] = 1
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))) * area

    # 4) tom da imagem nova igualado ao da arte, pelo fundo ao redor das pessoas
    anel = (cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (121, 121))) > 0) & (m == 0) & (d < 25)
    anel[:, :400] = False
    gf = g.astype(np.float32)
    for c in range(3):
        a, b = np.polyfit(gb[..., c][anel].astype(np.float32), ob[..., c][anel].astype(np.float32), 1)
        gf[..., c] = gf[..., c] * float(np.clip(a, 0.92, 1.08)) + float(np.clip(b, -8, 8))
    g = nitidez(np.clip(gf, 0, 255).astype(np.uint8), 1.0, 1.3)

    # 5) a folha da logomarca original fica por cima dos pés
    ys, xs = slice(1125, 1235), slice(812, 925)
    trecho = o[ys, xs].astype(np.int16)
    B, G, R = trecho[..., 0], trecho[..., 1], trecho[..., 2]
    folha = np.clip((G - 105) / 45.0, 0, 1) * np.clip((G - np.maximum(R, B) - 8) / 20.0, 0, 1)
    branco = np.clip((np.minimum(np.minimum(R, G), B) - 150) / 40.0, 0, 1)
    logo = np.clip(np.maximum(folha, branco), 0, 1).astype(np.float32)
    logo = cv2.GaussianBlur(cv2.dilate(logo, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))), (0, 0), 0.8)
    logo_total = np.zeros((H, W), np.float32)
    logo_total[ys, xs] = logo

    # 6) composição com borda suave
    mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 6)
    mf = np.clip((mf - 0.15) / 0.7, 0, 1) * (area > 0)
    mf = cv2.GaussianBlur(mf, (0, 0), 1.5) * (1 - logo_total)
    nova = o.astype(np.float32) * (1 - mf[..., None]) + g.astype(np.float32) * mf[..., None]
    return np.clip(nova + 0.5, 0, 255).astype(np.uint8), mf


def compor_google(o, nova, mf, gg):
    """Leva o mesmo trecho para o cartão da ilustração na arte do Google (1200 x 900)."""
    h, w = gg.shape[:2]
    sift = cv2.SIFT_create(4000)
    k1, d1 = sift.detectAndCompute(cv2.cvtColor(o, cv2.COLOR_BGR2GRAY), None)
    k2, d2 = sift.detectAndCompute(cv2.cvtColor(gg, cv2.COLOR_BGR2GRAY), None)
    pares = [a for a, b in cv2.BFMatcher().knnMatch(d1, d2, k=2) if a.distance < 0.7 * b.distance]
    origem = np.float32([k1[a.queryIdx].pt for a in pares])
    destino = np.float32([k2[a.trainIdx].pt for a in pares])
    A, _ = cv2.estimateAffinePartial2D(origem, destino, method=cv2.RANSAC, ransacReprojThreshold=1.5)
    wn = cv2.warpAffine(nova, A, (w, h), flags=cv2.INTER_AREA)
    wm = cv2.warpAffine(mf, A, (w, h), flags=cv2.INTER_LINEAR)
    # cartão de cantos arredondados medido na arte: x 660 a 1134, y 128 a 771, raio 16
    S = 4
    grande = np.zeros((h * S, w * S), np.uint8)
    x0, y0, x1, y1, r = 660, 128, 1135, 772, 16
    cv2.rectangle(grande, ((x0 + r) * S, y0 * S), ((x1 - r) * S - 1, y1 * S - 1), 255, -1)
    cv2.rectangle(grande, (x0 * S, (y0 + r) * S), (x1 * S - 1, (y1 - r) * S - 1), 255, -1)
    for cx, cy in [(x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)]:
        cv2.circle(grande, (cx * S, cy * S), r * S, 255, -1)
    cartao = cv2.resize(grande, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    M = (wm * cartao)[..., None]
    return np.clip(gg.astype(np.float32) * (1 - M) + wn.astype(np.float32) * M + 0.5, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    pasta = sys.argv[1].rstrip("/")
    original = cv2.imread(f"{pasta}/arte.jpg")
    canva = cv2.imread(f"{pasta}/canva-v2312.png")
    nova, mascara = compor_feed(original, canva)
    cv2.imwrite(f"{pasta}/arte-v2312.jpg", nova, [cv2.IMWRITE_JPEG_QUALITY, 96])
    google = compor_google(original, nova, mascara, cv2.imread(f"{pasta}/google.jpg"))
    cv2.imwrite(f"{pasta}/google-v2312.jpg", google, [cv2.IMWRITE_JPEG_QUALITY, 96])
