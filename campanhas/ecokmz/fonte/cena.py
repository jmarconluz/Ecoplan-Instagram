"""Ilustrações próprias da campanha ECOKMZ (SVG): fazenda vista do alto, camadas e laudo."""
import random

POLI = [(170, 130), (640, 80), (1010, 200), (1055, 520), (820, 770), (360, 795), (120, 520)]
POLI_S = " ".join(f"{x},{y}" for x, y in POLI)
CAR = [(x + dx, y + dy) for (x, y), (dx, dy) in zip(POLI, [(14, 18), (20, 10), (6, 16), (-8, 20), (-10, 4), (8, -10), (18, 6)])]
CAR_S = " ".join(f"{x},{y}" for x, y in CAR)


def defs(p):
    """Padrões da cena; p = prefixo único."""
    def listra(nome, base, linha, larg=4, tam=11, rot=-10):
        return (f'<pattern id="{p}{nome}" width="{tam}" height="{tam}" patternUnits="userSpaceOnUse" '
                f'patternTransform="rotate({rot})"><rect width="{tam}" height="{tam}" fill="{base}"/>'
                f'<path d="M0 {tam/2}H{tam}" stroke="{linha}" stroke-width="{larg}"/></pattern>')
    return ("<defs>" +
            listra("soja", "#5b8a3b", "#6a9a46") + listra("soja2", "#4e7d34", "#5c8c3e", rot=80) +
            listra("palha", "#b7a26a", "#c6b27c") + listra("solo", "#8a6a46", "#977652", larg=3) +
            listra("milho", "#3f6c31", "#4a7a3a", rot=80) + listra("algodao", "#9fb07a", "#b9c497", larg=3) +
            f'<pattern id="{p}mata" width="26" height="24" patternUnits="userSpaceOnUse">'
            f'<rect width="26" height="24" fill="#1e4a2c"/><circle cx="7" cy="7" r="6.5" fill="#2a6240"/>'
            f'<circle cx="20" cy="17" r="6.5" fill="#276039"/><circle cx="19" cy="5" r="3" fill="#33704a"/></pattern>'
            f'<pattern id="{p}alerta" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="14" height="14" fill="rgba(110,85,20,.55)"/><path d="M0 0V14" stroke="#F0B43C" stroke-width="5"/></pattern>'
            f'<clipPath id="{p}dentro"><polygon points="{POLI_S}"/></clipPath>'
            f'<clipPath id="{p}placa"><rect width="1200" height="900"/></clipPath>'
            "</defs>")


def fazenda(p, seed=3):
    """Fazenda do Oeste vista do alto, em 1200 x 900."""
    rnd = random.Random(seed)
    tipos = ["soja", "soja", "soja2", "palha", "solo", "milho", "algodao", "soja", "palha"]
    s = [f'<rect width="1200" height="900" fill="#c7b184"/>']
    s.append('<g transform="rotate(-9 600 450)">')
    for i, x in enumerate(range(-260, 1460, 236)):
        for j, y in enumerate(range(-260, 1160, 196)):
            t = tipos[(i * 3 + j * 5 + seed) % len(tipos)]
            s.append(f'<rect x="{x+7}" y="{y+7}" width="222" height="182" fill="url(#{p}{t})"/>')
    s.append("</g>")
    # mata nativa (reserva legal) e vereda
    s.append(f'<path d="M-30 90 C80 60 230 120 290 230 S250 470 190 560 S70 690 -30 700 Z" fill="url(#{p}mata)"/>')
    s.append(f'<path d="M-30 860 C150 790 330 880 560 820 S880 700 1230 780" fill="none" stroke="url(#{p}mata)" stroke-width="96" stroke-linecap="round"/>')
    s.append('<path d="M-30 860 C150 790 330 880 560 820 S880 700 1230 780" fill="none" stroke="#4d93bd" stroke-width="15" stroke-linecap="round"/>')
    # estradas
    s.append('<path d="M120 900 C200 700 330 620 380 560 S520 430 700 470 S980 520 1200 430" fill="none" stroke="#d8c59c" stroke-width="9"/>')
    # pivôs
    for cx, cy, r, colh in [(520, 360, 118, False), (790, 300, 100, True), (700, 590, 108, False), (965, 610, 78, False)]:
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#78a948"/>')
        if colh:
            s.append(f'<path d="M{cx} {cy} L{cx+r} {cy} A{r} {r} 0 0 1 {cx-r*0.5:.0f} {cy+r*0.866:.0f} Z" fill="#c4ae74"/>')
        for k in (0.72, 0.44, 0.18):
            s.append(f'<circle cx="{cx}" cy="{cy}" r="{r*k:.0f}" fill="none" stroke="#91c25c" stroke-opacity=".75" stroke-width="5"/>')
        s.append(f'<path d="M{cx} {cy} L{cx+r*0.92:.0f} {cy-r*0.39:.0f}" stroke="#eef0e6" stroke-width="4" stroke-linecap="round"/>')
        s.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#eef0e6"/>')
    # sede com silos e galpão
    s.append('<g transform="translate(300 590) rotate(-9)"><rect x="0" y="0" width="74" height="34" fill="#e9e3d3"/>'
             '<rect x="86" y="4" width="46" height="28" fill="#b8573a"/><circle cx="150" cy="10" r="11" fill="#d7dade"/>'
             '<circle cx="150" cy="36" r="11" fill="#d7dade"/><circle cx="174" cy="22" r="11" fill="#d7dade"/>'
             '<circle cx="-16" cy="44" r="10" fill="#2f6a3c"/><circle cx="90" cy="54" r="9" fill="#2f6a3c"/></g>')
    return "".join(s)


def kml(p, vertices=True, rotulo=True, fora=True, larg=6, fora_op=.55):
    """Perímetro do KML por cima da fazenda."""
    s = []
    if fora:
        s.append(f'<path fill-rule="evenodd" fill="rgba(4,24,15,{fora_op})" d="M0 0H1200V900H0Z M{POLI_S.replace(" ", " L")}Z"/>')
    s.append(f'<polygon points="{POLI_S}" fill="rgba(183,222,71,.07)" stroke="#B7DE47" stroke-width="{larg}" stroke-linejoin="round"/>')
    if vertices:
        for x, y in POLI:
            s.append(f'<circle cx="{x}" cy="{y}" r="11" fill="#fff" stroke="#0D3E2B" stroke-width="4"/>')
    if rotulo:
        s.append('<g transform="translate(830 108)"><rect width="240" height="58" rx="29" fill="#0D3E2B" stroke="#B7DE47" stroke-width="3"/>'
                 '<path d="M26 16h18l8 8v20H26z" fill="none" stroke="#B7DE47" stroke-width="3" stroke-linejoin="round"/>'
                 '<text x="64" y="38" font-family="Poppins" font-weight="700" font-size="23" fill="#fff">fazenda.kml</text></g>')
    return "".join(s)


def svg_fazenda(p, w, h, vb="0 0 1200 900", extra="", **kw):
    return (f'<svg width="{w}" height="{h}" viewBox="{vb}" preserveAspectRatio="xMidYMid slice" '
            f'xmlns="http://www.w3.org/2000/svg">{defs(p)}{fazenda(p)}{extra}{kml(p, **kw)}</svg>')


# ---------------------------------------------------------------- camadas em perspectiva
def camadas(p, w, h, cx, base_y, s=0.42, gap=70, rotulos=True, rot_x=None, fonte=22):
    """Pilha de 4 placas em perspectiva: fazenda + KML, safras, embargos e desmatamento, INCRA e CAR."""
    a, b, c, d = 0.866 * s, 0.35 * s, -0.866 * s, 0.35 * s

    def tf(k):
        return f"translate({cx} {base_y - k * gap}) matrix({a:.4f} {b:.4f} {c:.4f} {d:.4f} 0 0) translate(-600 -450)"

    vidro = 'fill="rgba(10,52,36,.62)" stroke="rgba(183,222,71,.6)" stroke-width="5"'
    sombra = f'<filter id="{p}sb" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="18" stdDeviation="16" flood-color="#021a10" flood-opacity=".55"/></filter>'
    out = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">',
           defs(p).replace("</defs>", sombra + "</defs>")]
    # placa 0: fazenda com o KML
    out.append(f'<g transform="{tf(0)}" filter="url(#{p}sb)"><rect width="1200" height="900" fill="#c7b184"/>'
               f'<g clip-path="url(#{p}placa)">{fazenda(p)}{kml(p, rotulo=False, larg=9, fora_op=.32)}</g>'
               '<rect width="1200" height="900" fill="none" stroke="#B7DE47" stroke-width="6"/></g>')
    # placa 1: safras por satélite (vigor da lavoura)
    cores = ["#1a9850", "#66bd63", "#a6d96a", "#d9ef8b", "#fee08b", "#66bd63", "#1a9850", "#a6d96a"]
    blocos = []
    rnd = random.Random(11)
    for i, x in enumerate(range(-260, 1460, 236)):
        for j, y in enumerate(range(-260, 1160, 196)):
            blocos.append(f'<rect x="{x+7}" y="{y+7}" width="222" height="182" fill="{cores[(i*5+j*3)%len(cores)]}" fill-opacity=".72"/>')
    out.append(f'<g transform="{tf(1)}" filter="url(#{p}sb)"><rect width="1200" height="900" {vidro}/>'
               f'<g clip-path="url(#{p}dentro)"><g transform="rotate(-9 600 450)">{"".join(blocos)}</g></g>'
               f'<polygon points="{POLI_S}" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="5"/></g>')
    # placa 2: embargos e desmatamento
    out.append(f'<g transform="{tf(2)}" filter="url(#{p}sb)"><rect width="1200" height="900" {vidro}/>'
               f'<polygon points="{POLI_S}" fill="none" stroke="rgba(255,255,255,.45)" stroke-width="5" stroke-dasharray="18 14"/>'
               f'<path d="M220 300 L380 260 L420 420 L250 460 Z" fill="url(#{p}alerta)" stroke="#F0B43C" stroke-width="6"/>'
               f'<path d="M860 560 L960 530 L990 640 L880 660 Z" fill="url(#{p}alerta)" stroke="#F0B43C" stroke-width="6" opacity=".8"/>'
               '<circle cx="610" cy="250" r="16" fill="#F0B43C"/><circle cx="700" cy="700" r="12" fill="#F0B43C" opacity=".8"/></g>')
    # placa 3: INCRA (SIGEF) e CAR
    out.append(f'<g transform="{tf(3)}" filter="url(#{p}sb)"><rect width="1200" height="900" {vidro}/>'
               f'<polygon points="{POLI_S}" fill="rgba(255,255,255,.08)" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>'
               f'<polygon points="{CAR_S}" fill="none" stroke="#B7DE47" stroke-width="6" stroke-dasharray="22 14" stroke-linejoin="round"/>'
               + "".join(f'<rect x="{x-10}" y="{y-10}" width="20" height="20" fill="#fff"/>' for x, y in POLI) + "</g>")
    if rotulos:
        nomes = [["Seu KML"], ["Safras por satélite"], ["Embargos e", "desmatamento"], ["INCRA (SIGEF)", "e CAR"]]
        rx = cx + 0.866 * s * 1050
        ry0 = 0.35 * s * 150
        tx = rot_x if rot_x is not None else rx + 34
        for k, linhas in enumerate(nomes):
            y = base_y - k * gap + ry0
            out.append(f'<path d="M{rx+6:.0f} {y:.0f} H{tx-10:.0f}" stroke="#B7DE47" stroke-width="2.5" stroke-dasharray="4 5"/>'
                       f'<circle cx="{rx:.0f}" cy="{y:.0f}" r="7" fill="#B7DE47"/>')
            for li, t in enumerate(linhas):
                out.append(f'<text x="{tx:.0f}" y="{y + 8 + (li - (len(linhas)-1)/2) * (fonte*1.25):.0f}" font-family="Poppins" '
                           f'font-weight="600" font-size="{fonte}" fill="#fff">{t}</text>')
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- laudo (dados de exemplo)
def laudo(w=640, mapa=True, codigo="EKZ-7Q4M2H", data="dd/mm/aaaa"):
    linhas = [("v", "Situação fundiária", "SIGEF e CAR coincidem"),
              ("v", "Restrições legais", "Sem sobreposição"),
              ("a", "Passivo ambiental", "Alerta de 2021 a conferir"),
              ("v", "Aptidão agrícola", "86% mecanizável")]
    cor = {"v": "#3aa356", "a": "#F0B43C", "r": "#d9553b"}
    itens = "".join(
        f'<li><i style="background:{cor[c]}"></i><b>{t}</b><span>{d}</span></li>' for c, t, d in linhas)
    mapa_html = (f'<div class="ld-mapa">{svg_fazenda("ld", 560, 250, vb="60 40 1080 800", rotulo=False, vertices=False, larg=7, extra='<path d="M200 300 L360 262 L392 400 L228 432 Z" fill="url(#ldalerta)" stroke="#F0B43C" stroke-width="7"/>')}</div>'
                 if mapa else "")
    return f"""<div class="laudo" style="width:{w}px">
<div class="ld-cab"><img src="file:///home/claude/ecoplan-instagram/marca/logo_ecoplan.png"><p><b>Laudo analítico · ECOKMZ</b><span>Código {codigo}</span></p></div>
<p class="ld-im"><b>Fazenda modelo</b><span>Barreiras-BA · 1 área · 312 ha</span></p>
{mapa_html}<ul>{itens}</ul><p class="ld-rod">Dados de exemplo</p></div>"""


CSS_LAUDO = """
.laudo{background:#fbfbf6;border-radius:22px;padding:28px 30px 22px;color:#173a2a;box-shadow:0 30px 60px rgba(0,0,0,.35)}
.ld-cab{display:flex;align-items:center;gap:18px;border-bottom:2px solid #e3e6da;padding-bottom:14px}
.ld-cab img{width:104px;background:#0D3E2B;border-radius:10px;padding:8px 10px}
.ld-cab b{display:block;font-size:22px}.ld-cab span{font-size:16px;color:#5d6f63}
.ld-im{margin:14px 0 12px;font-size:16px;color:#5d6f63}.ld-im b{display:block;font-size:24px;color:#173a2a}
.ld-mapa{border-radius:14px;overflow:hidden;height:250px;margin-bottom:14px}
.ld-mapa svg{width:100%;height:100%;display:block}
.laudo ul{list-style:none}
.laudo li{display:grid;grid-template-columns:22px 1fr auto;align-items:center;gap:12px;padding:10px 0;border-top:1px solid #e9ebe2}
.laudo li i{width:20px;height:20px;border-radius:50%;display:block}
.laudo li b{font-size:19px}.laudo li span{font-size:17px;color:#5d6f63}
.ld-rod{font-size:14px;color:#8a978e;text-align:right;margin-top:8px}
"""
