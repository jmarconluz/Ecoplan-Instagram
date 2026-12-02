import cv2, glob, numpy as np, sys
fotos = sorted(glob.glob(sys.argv[1] + '/*'))
RAIZ = str(__import__('pathlib').Path(__file__).resolve().parents[2])
alvos = sorted(set(glob.glob(RAIZ + '/**/*.jpg', recursive=True) + glob.glob(RAIZ + '/**/*.png', recursive=True)))
sift = cv2.SIFT_create(2000)
def feat(p, m=900):
    im = cv2.imread(p, cv2.IMREAD_GRAYSCALE)
    if im is None: return None
    s = m / max(im.shape)
    im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    return sift.detectAndCompute(im, None)
fa = {a: feat(a) for a in alvos}
flann = cv2.FlannBasedMatcher(dict(algorithm=1, trees=5), dict(checks=40))
for f in fotos:
    k1, d1 = feat(f, 1400)
    best = []
    for a, r in fa.items():
        if r is None or r[1] is None or len(r[0]) < 10: continue
        k2, d2 = r
        ms = flann.knnMatch(d1, d2, k=2)
        good = [m for m, n in (x for x in ms if len(x) == 2) if m.distance < 0.75 * n.distance]
        if len(good) < 10: continue
        src = np.float32([k1[m.queryIdx].pt for m in good]); dst = np.float32([k2[m.trainIdx].pt for m in good])
        H, mask = cv2.findHomography(src, dst, cv2.RANSAC, 8.0)
        inl = int(mask.sum()) if mask is not None else 0
        if inl >= 15: best.append((inl, a.replace(RAIZ + '/', '')))
    best.sort(reverse=True)
    print(f.split('/')[-1][-20:], '->', best[:3], flush=True)
