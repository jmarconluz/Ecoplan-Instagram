"""Dia Mundial do Solo (05/12/2026): carrossel de 3 slides, Story e versão do Google."""
import sys, pathlib
sys.path.insert(0, "/home/claude/ecoplan-instagram/campanhas/ecokmz/fonte")
import common
from common import contornos, CSS_BASE, LOGO, pagina, render

OUT = pathlib.Path("/home/claude/solo/out")
OUT.mkdir(parents=True, exist_ok=True)
common.OUT = OUT
FOTO = pathlib.Path("/home/claude/fotos_solo/1535379453347-1ffd615e2e08.jpg").as_uri()

CSS = """
.foto{position:absolute;left:0;top:0;width:100%;background-size:cover;background-repeat:no-repeat}
.foto:after{content:'';position:absolute;inset:0;
 background:linear-gradient(to bottom,rgba(6,30,20,.55) 0,rgba(6,30,20,0) 190px,rgba(13,62,43,0) 58%,#0D3E2B 100%)}
.sub{position:absolute;left:64px;right:64px;font-size:28px;line-height:1.45;color:rgba(255,255,255,.92)}
.arr{position:absolute;left:64px;bottom:58px;font-size:22px;font-weight:600;color:#fff}
.arr span{color:#B7DE47}
.lins{position:absolute;left:64px;right:64px}
.lin{display:grid;grid-template-columns:92px 1fr;align-items:center;padding:18px 0;border-bottom:1px solid rgba(255,255,255,.16)}
.lin:last-child{border-bottom:0}
.lin .k{width:62px;height:62px;border-radius:50%;background:#B7DE47;color:#0D3E2B;font-size:32px;font-weight:700;
 display:flex;align-items:center;justify-content:center}
.lin b{display:block;font-size:34px;font-weight:600;line-height:1.2}
.lin span{display:block;font-size:24px;color:rgba(255,255,255,.86);line-height:1.35;margin-top:4px}
.cards{position:absolute;left:64px;right:64px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.card{border-radius:18px;padding:20px 24px}
.card b{display:block;font-size:54px;line-height:1.1;font-weight:700}
.card span{display:block;font-size:22px;line-height:1.3;margin-top:4px}
.c1{background:#F6F7F0;color:#0D3E2B}
.c2{background:#B7DE47;color:#0D3E2B}
.tel{position:absolute;left:64px;font-size:40px;font-weight:700;line-height:1.35}
.tel small{display:inline-block;width:178px;font-size:24px;font-weight:500;color:#B7DE47}
.fonte{position:absolute;left:64px;font-size:20px;color:rgba(255,255,255,.72)}
.big{position:absolute;left:64px;font-weight:700;color:#B7DE47;line-height:1}
.bigtx{position:absolute;font-size:28px;line-height:1.38;color:#fff}
.ilu{position:absolute;left:64px}
.tag{position:absolute;font-weight:700;font-size:22px;padding:8px 16px;border-radius:7px;letter-spacing:.4px}
.tg{background:#B7DE47;color:#0D3E2B}.ta{background:#F0B43C;color:#3a2405}
.leg{position:absolute;font-size:22px;line-height:1.45;color:rgba(255,255,255,.88)}
.leg b{color:#fff}
.chips{position:absolute;left:64px;right:64px;display:flex;flex-direction:column;gap:14px}
.chip{border:2px solid rgba(183,222,71,.75);font-weight:600;font-size:30px;padding:14px 24px;border-radius:44px;align-self:flex-start}
.chip b{color:#B7DE47;margin-right:10px}
"""


def tit(top, linhas, tam=64, left=64):
    sp = "<br>".join(f"<span class='{c}'>{t}</span>" for c, t in linhas)
    return f"<div class='tit' style='top:{top}px;left:{left}px;font-size:{tam}px'>{sp}</div>"


# ---------- ilustrações (SVG próprio) ----------
def soja(x, y, s=1.0, cor="#7FBF3F", cor2="#5E9E2A"):
    """Pé de soja simples (caule e folhas trifolioladas) com base no ponto (x, y)."""
    return (f"<g transform='translate({x},{y}) scale({s})'>"
            f"<path d='M0 0 C2 -20 -2 -40 0 -62' stroke='{cor2}' stroke-width='5' fill='none' stroke-linecap='round'/>"
            f"<ellipse cx='-16' cy='-46' rx='16' ry='8' transform='rotate(-30 -16 -46)' fill='{cor}'/>"
            f"<ellipse cx='16' cy='-40' rx='16' ry='8' transform='rotate(28 16 -40)' fill='{cor}'/>"
            f"<ellipse cx='0' cy='-72' rx='9' ry='15' fill='{cor}'/>"
            f"<ellipse cx='-14' cy='-62' rx='13' ry='7' transform='rotate(-40 -14 -62)' fill='{cor2}'/>"
            f"<ellipse cx='14' cy='-60' rx='13' ry='7' transform='rotate(40 14 -60)' fill='{cor2}'/></g>")


def gotas(x, y, n=3, dy=46, desce=True):
    out = ""
    for i in range(n):
        yy = y + i * dy
        out += (f"<path d='M{x} {yy} l0 22 M{x-8} {yy+14} l8 10 l8 -10' stroke='#7CCBF2' stroke-width='4' "
                f"fill='none' stroke-linecap='round' stroke-linejoin='round' opacity='{1 - i*0.2:.2f}'/>")
    return out


def raiz_profunda(x, y0, y1, seed=0):
    import random
    r = random.Random(seed)
    d = f"M{x} {y0} C{x-6} {y0+80} {x+8} {y0+170} {x+2} {y1}"
    out = f"<path d='{d}' stroke='#EADFC4' stroke-width='6' fill='none' stroke-linecap='round'/>"
    for i in range(7):
        yy = y0 + 40 + i * (y1 - y0 - 60) / 7
        lado = -1 if i % 2 else 1
        comp = r.uniform(40, 80) * (1 - i * 0.07)
        out += (f"<path d='M{x} {yy:.0f} q{lado*comp*0.5:.0f} {comp*0.35:.0f} {lado*comp:.0f} {comp*0.75:.0f}' "
                f"stroke='#EADFC4' stroke-width='3' fill='none' stroke-linecap='round' opacity='.9'/>")
    return out


def grumos(x0, y0, w, h, n, seed, cor="#8B6440", r0=7, r1=15, alt=None):
    import random
    r = random.Random(seed)
    out = ""
    for _ in range(n):
        cx, cy = r.uniform(x0 + 8, x0 + w - 8), r.uniform(y0 + 8, y0 + h - 8)
        rr = r.uniform(r0, r1)
        c = cor if (alt is None or r.random() < .6) else alt
        out += f"<ellipse cx='{cx:.0f}' cy='{cy:.0f}' rx='{rr:.1f}' ry='{rr*0.8:.1f}' fill='{c}'/>"
    return out


def poros(x0, y0, w, h, n, seed):
    import random
    r = random.Random(seed)
    return "".join(
        f"<circle cx='{r.uniform(x0+6, x0+w-6):.0f}' cy='{r.uniform(y0+6, y0+h-6):.0f}' r='{r.uniform(3,6):.1f}' fill='#2A1A0F' opacity='.75'/>"
        for _ in range(n))


def painel(x, y, w, h, compactado, uid):
    """Perfil de solo: bem manejado (raiz funda, água entra) ou compactado (raiz trava, água escorre)."""
    sup = 96
    g = (f"<defs><clipPath id='c{uid}'><rect x='{x}' y='{y}' width='{w}' height='{h}' rx='22'/></clipPath>"
         f"<linearGradient id='s{uid}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#7A5434'/>"
         f"<stop offset='1' stop-color='#4C3220'/></linearGradient></defs>")
    g += f"<g clip-path='url(#c{uid})'>"
    g += f"<rect x='{x}' y='{y}' width='{w}' height='{sup}' fill='#164F38'/>"
    g += f"<rect x='{x}' y='{y+sup}' width='{w}' height='{h-sup}' fill='url(#s{uid})'/>"
    # palhada na superfície
    g += f"<rect x='{x}' y='{y+sup-6}' width='{w}' height='10' fill='#C9A55C' opacity='{0.25 if compactado else 0.9}'/>"
    if not compactado:
        g += grumos(x, y + sup + 4, w, h - sup - 4, 120, 3 + uid, "#946B45", 6, 14, "#5E3F27")
        g += poros(x, y + sup + 4, w, h - sup - 4, 90, 9 + uid)
        for i, px in enumerate([x + w * 0.28, x + w * 0.72]):
            g += raiz_profunda(px, y + sup + 2, y + h - 40, seed=i + 5)
            g += soja(px, y + sup - 2, 1.05)
        g += gotas(x + w * 0.5, y + sup + 30, 4, 52)
        g += gotas(x + w * 0.1, y + sup + 60, 3, 52)
        g += gotas(x + w * 0.9, y + sup + 50, 3, 52)
        # minhoca
        mx, my = x + w * 0.62, y + h - 120
        g += (f"<path d='M{mx-40} {my} q20 -22 40 0 t40 0' stroke='#D98C8C' stroke-width='9' fill='none' "
              f"stroke-linecap='round'/>")
    else:
        top_c, alt_c = y + sup + 70, 110
        g += grumos(x, y + sup + 4, w, 66, 30, 4 + uid, "#8E6743", 5, 11)
        g += poros(x, y + sup + 4, w, 66, 18, 11 + uid)
        # camada compactada: lâminas achatadas
        g += f"<rect x='{x}' y='{top_c}' width='{w}' height='{alt_c}' fill='#3A2616'/>"
        for i in range(9):
            yy = top_c + 8 + i * 11.5
            off = (i % 2) * 22
            g += (f"<path d='M{x-20+off} {yy:.0f} " + " ".join(
                f"h{30} m14 0" for _ in range(int(w / 44) + 2)) +
                  f"' stroke='#5A3D25' stroke-width='5' stroke-linecap='round'/>")
        g += f"<rect x='{x}' y='{top_c+alt_c}' width='{w}' height='{h}' fill='#5A3C26' opacity='.55'/>"
        g += poros(x, top_c + alt_c + 6, w, h - (top_c + alt_c - y) - 10, 14, 13 + uid)
        for i, px in enumerate([x + w * 0.28, x + w * 0.72]):
            lado = -1 if i == 0 else 1
            g += (f"<path d='M{px} {y+sup+2} C{px-4} {y+sup+30} {px+3} {top_c-20} {px} {top_c-6} "
                  f"Q{px} {top_c+2} {px+lado*20} {top_c+2} L{px+lado*96} {top_c+6}' stroke='#EADFC4' "
                  f"stroke-width='6' fill='none' stroke-linecap='round'/>")
            g += (f"<path d='M{px+lado*40} {top_c+3} q{lado*10} -18 {lado*34} -22 M{px} {y+sup+30} "
                  f"q{-lado*16} 10 {-lado*30} 26' stroke='#EADFC4' stroke-width='3' fill='none' stroke-linecap='round'/>")
            g += soja(px, y + sup - 2, 0.82, "#C2B54A", "#9C9233")
        # água escorrendo na superfície e poça
        g += (f"<ellipse cx='{x + w*0.5:.0f}' cy='{y+sup-2}' rx='58' ry='9' fill='#7CCBF2' opacity='.85'/>")
        for sx in (x + w * 0.12, x + w * 0.86):
            g += (f"<path d='M{sx:.0f} {y+30} l0 30 M{sx-8:.0f} {y+48} l8 10 l8 -10' stroke='#7CCBF2' stroke-width='4' "
                  f"fill='none' stroke-linecap='round' stroke-linejoin='round'/>")
        g += (f"<path d='M{x + w*0.18:.0f} {y+sup-16} h{w*0.2:.0f} m-14 -8 l14 8 l-14 8' stroke='#7CCBF2' "
              f"stroke-width='4' fill='none' stroke-linecap='round' stroke-linejoin='round'/>")
        g += (f"<rect x='{x + w/2 - 138:.0f}' y='{top_c + alt_c/2 - 20:.0f}' width='276' height='40' rx='20' "
              f"fill='#F0B43C'/><text x='{x + w/2:.0f}' y='{top_c + alt_c/2 + 8:.0f}' text-anchor='middle' "
              f"font-family='Poppins' font-weight='700' font-size='21' fill='#3a2405'>camada compactada</text>")
    g += "</g>"
    g += f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='22' fill='none' stroke='rgba(255,255,255,.18)' stroke-width='2'/>"
    return g


def ilu_comparacao(w=952, h=560):
    pw = (w - 32) // 2
    return (f"<svg width='{w}' height='{h}' viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg'>"
            + painel(0, 0, pw, h, False, 1) + painel(pw + 32, 0, pw, h, True, 2) + "</svg>")


def ilu_raiz_unica(w=952, h=520):
    """Story: um único perfil largo, com a raiz que trava na camada compactada."""
    g = f"<svg width='{w}' height='{h}' viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg'>"
    g += (f"<defs><clipPath id='cs'><rect width='{w}' height='{h}' rx='26'/></clipPath>"
          f"<linearGradient id='ss' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#7A5434'/>"
          f"<stop offset='1' stop-color='#4C3220'/></linearGradient></defs><g clip-path='url(#cs)'>")
    sup, top_c, alt_c = 110, 250, 104
    g += f"<rect width='{w}' height='{sup}' fill='#164F38'/>"
    g += f"<rect y='{sup}' width='{w}' height='{h-sup}' fill='url(#ss)'/>"
    g += grumos(0, sup + 4, w, top_c - sup - 8, 70, 21, "#946B45", 6, 13, "#5E3F27")
    g += poros(0, sup + 4, w, top_c - sup - 8, 50, 22)
    g += f"<rect y='{top_c}' width='{w}' height='{alt_c}' fill='#3A2616'/>"
    for i in range(8):
        yy = top_c + 9 + i * 12
        off = (i % 2) * 22
        g += (f"<path d='M{-20+off} {yy} " + " ".join("h30 m14 0" for _ in range(int(w / 44) + 2)) +
              "' stroke='#5A3D25' stroke-width='5' stroke-linecap='round'/>")
    g += f"<rect y='{top_c+alt_c}' width='{w}' height='{h}' fill='#5A3C26' opacity='.55'/>"
    # três plantas: raízes que batem e entortam
    for i, px in enumerate([w * 0.2, w * 0.5, w * 0.8]):
        lado = 1 if i != 2 else -1
        g += (f"<path d='M{px:.0f} {sup+2} C{px-5:.0f} {sup+50} {px+4:.0f} {top_c-30} {px:.0f} {top_c-8} "
              f"Q{px:.0f} {top_c+2} {px+lado*22:.0f} {top_c+2} L{px+lado*120:.0f} {top_c+8}' stroke='#EADFC4' "
              f"stroke-width='7' fill='none' stroke-linecap='round'/>")
        g += (f"<path d='M{px:.0f} {sup+44} q-18 12 -34 30 M{px:.0f} {sup+80} q18 10 32 28 "
              f"M{px+lado*60:.0f} {top_c+5} q{lado*8} -16 {lado*30} -20' stroke='#EADFC4' stroke-width='3' "
              f"fill='none' stroke-linecap='round'/>")
        g += soja(px, sup - 2, 1.0, "#C2B54A", "#9C9233")
    # água parada
    g += f"<ellipse cx='{w*0.35:.0f}' cy='{sup-2}' rx='70' ry='10' fill='#7CCBF2' opacity='.85'/>"
    g += f"<ellipse cx='{w*0.66:.0f}' cy='{sup-2}' rx='50' ry='8' fill='#7CCBF2' opacity='.85'/>"
    g += (f"<rect x='{w/2-150:.0f}' y='{top_c+alt_c/2-22:.0f}' width='300' height='44' rx='22' fill='#F0B43C'/>"
          f"<text x='{w/2:.0f}' y='{top_c+alt_c/2+9:.0f}' text-anchor='middle' font-family='Poppins' font-weight='700' "
          f"font-size='24' fill='#3a2405'>camada compactada</text>")
    g += (f"<text x='{w-30}' y='{h-34}' text-anchor='end' font-family='Poppins' font-weight='600' font-size='24' "
          f"fill='rgba(255,255,255,.85)'>Abaixo dela, a raiz não chega</text>")
    g += "</g></svg>"
    return g


TEL = ("<div class='tel' style='top:{t}px'><small>Telefone</small>(77) 3611-2464<br>"
       "<small>WhatsApp</small>(77) 99971-4185</div>")
SELO = "5 de dezembro · Dia Mundial do Solo"


def pag(w, h, corpo, seed=7, contorno=True):
    return pagina(w, h, corpo, css=CSS, seed=seed, contorno=contorno)


pecas = []

# Slide 1: capa com foto
pecas.append(("slide-1", 1080, 1350, pag(1080, 1350, f"""
<div class="foto" style="height:960px;background-image:url('{FOTO}');background-position:50% 40%"></div>
<div class="selo" style="left:64px;top:58px">{SELO}</div>
<div class="cont"><b>1</b>/3</div>
{tit(840, [('l1', 'Solo compactado'), ('l2', 'produz menos.')], 76)}
<p class="sub" style="top:1046px">Em 2026, a FAO dedica o dia à compactação do solo: com menos poros, a água infiltra menos e a raiz não se aprofunda.</p>
<p class="arr">Arraste para o lado <span>→</span></p>
<img class="logo" src="{LOGO}">""", seed=11)))

# Slide 2: o que acontece embaixo da terra
pecas.append(("slide-2", 1080, 1350, pag(1080, 1350, f"""
<div class="selo" style="left:64px;top:58px">Embaixo da terra</div>
<div class="cont"><b>2</b>/3</div>
{tit(126, [('l1', 'Compactado, o solo trava'), ('l2', 'a raiz e a água.')], 52)}
<div class="tag tg" style="left:64px;top:294px">Solo bem manejado</div>
<div class="tag ta" style="left:556px;top:294px">Solo compactado</div>
<div class="ilu" style="top:350px">{ilu_comparacao(952, 510)}</div>
<p class="leg" style="left:64px;top:880px;width:460px"><b>Poros abertos:</b> a água entra e a raiz vai fundo.</p>
<p class="leg" style="left:556px;top:880px;width:460px"><b>Poros esmagados:</b> a água escorre e a raiz fica rasa.</p>
<div class="big" style="top:1010px;font-size:104px">6% a 34%</div>
<p class="bigtx" style="left:64px;right:64px;top:1128px">de perda na produtividade de grãos, como a soja, conforme a cultura, o solo e o clima.</p>
<p class="fonte" style="bottom:62px">Fonte: FAO, Dia Mundial do Solo 2026.</p>
<img class="logo" src="{LOGO}">""", seed=23)))

# Slide 3: como evitar + contatos
pecas.append(("slide-3", 1080, 1350, pag(1080, 1350, f"""
<div class="selo" style="left:64px;top:58px">No dia a dia da fazenda</div>
<div class="cont"><b>3</b>/3</div>
{tit(126, [('l1', 'Como evitar'), ('l2', 'a compactação')], 60)}
<div class="lins" style="top:300px">
 <div class="lin"><div class="k">1</div><div><b>Planeje o trânsito das máquinas</b><span>Rotas fixas deixam menos área pisoteada.</span></div></div>
 <div class="lin"><div class="k">2</div><div><b>Respeite a umidade do solo</b><span>Evite operar com o solo encharcado.</span></div></div>
 <div class="lin"><div class="k">3</div><div><b>Mantenha o solo coberto</b><span>Palhada e raízes ajudam a manter a estrutura.</span></div></div>
</div>
<div class="cards" style="top:690px">
 <div class="card c1"><b>95%</b><span>dos alimentos vêm do solo</span></div>
 <div class="card c2"><b>1.000 anos</b><span>podem ser necessários para formar 2 a 3 cm de solo</span></div>
</div>
<p class="sub" style="top:892px;font-size:25px">Do alto, drone e satélite mostram as manchas de menor vigor na lavoura, para conferir no campo.</p>
{TEL.format(t=1010)}
<p class="fonte" style="bottom:62px">Fonte: FAO, Dia Mundial do Solo 2026.</p>
<img class="logo" src="{LOGO}">""", seed=31)))

# Story 1080x1920
pecas.append(("story", 1080, 1920, pag(1080, 1920, f"""
<div class="selo" style="left:64px;top:120px">{SELO}</div>
{tit(190, [('l1', 'Solo compactado'), ('l2', 'produz menos.')], 80)}
<div class="ilu" style="top:420px">{ilu_raiz_unica(952, 480)}</div>
<div class="big" style="top:935px;font-size:150px">até 34%</div>
<p class="bigtx" style="left:64px;right:64px;top:1096px;font-size:30px">de perda na produtividade de grãos, como a soja (FAO, 2026).</p>
<div class="chips" style="top:1212px">
 <div class="chip" style="font-size:28px;padding:10px 22px"><b>1</b>Máquinas em rotas planejadas</div>
 <div class="chip" style="font-size:28px;padding:10px 22px"><b>2</b>Nada de operar no solo encharcado</div>
</div>
{TEL.format(t=1370)}
<img class="logo" src="{LOGO}" style="width:220px;bottom:90px">""", seed=41)))

# Google 1200x900
pecas.append(("google", 1200, 900, pag(1200, 900, f"""
<div class="selo" style="left:64px;top:140px">Dia Mundial do Solo</div>
{tit(218, [('l1', 'Solo compactado'), ('l2', 'produz menos.')], 56)}
<p class="sub" style="top:420px;right:auto;width:560px;font-size:26px">A compactação pode reduzir de 6% a 34% a produtividade de grãos, como a soja. Planeje o trânsito das máquinas e mantenha o solo coberto.</p>
<p class="fonte" style="top:640px">Fonte: FAO, Dia Mundial do Solo 2026.</p>
<img src="{LOGO}" style="position:absolute;left:64px;top:690px;width:150px">
<div style="position:absolute;left:676px;top:128px;width:476px;height:644px;border-radius:24px;overflow:hidden;
 background-image:url('{FOTO}');background-size:cover;background-position:50% 45%"></div>""", seed=51)))

if __name__ == "__main__":
    render(pecas)
    print("ok", [p[0] for p in pecas])
