"""Arte e vídeo curto do ECOKMZ para enviar a clientes pelo WhatsApp."""
import subprocess, shutil
from common import *
from cena import *


def lente(p, w, h, cx, cy, r, vb_scale=1.0, tx=0, ty=0, esc_in=0.5):
    """Fazenda escurecida com uma lupa que revela a área com o KML."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
{defs(p)}
<defs><clipPath id="{p}lupa"><circle class="lupa-c" cx="{cx}" cy="{cy}" r="{r}"/></clipPath>
<radialGradient id="{p}vh" cx="50%" cy="50%" r="50%"><stop offset=".75" stop-color="#B7DE47" stop-opacity="0"/><stop offset="1" stop-color="#B7DE47" stop-opacity=".25"/></radialGradient></defs>
<g transform="translate({tx} {ty}) scale({vb_scale})">{fazenda(p)}</g>
<rect width="{w}" height="{h}" fill="rgba(6,32,21,.78)"/>
<g clip-path="url(#{p}lupa)"><rect width="{w}" height="{h}" fill="#c7b184"/><g transform="translate({cx - 600*esc_in:.0f} {cy - 450*esc_in:.0f}) scale({esc_in})">{fazenda(p)}{kml(p, rotulo=False, fora=True, larg=10, fora_op=.4)}</g>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{p}vh)"/></g>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#B7DE47" stroke-width="14"/>
<path d="M{cx + r*0.72:.0f} {cy + r*0.72:.0f} L{cx + r*1.12:.0f} {cy + r*1.12:.0f}" stroke="#B7DE47" stroke-width="34" stroke-linecap="round"/>
</svg>"""


CSS = """
.hero{position:absolute;left:0;top:0}
.fade{position:absolute;left:0;right:0;height:260px;background:linear-gradient(180deg,rgba(13,62,43,0),#0D3E2B)}
.tag{position:absolute;background:#0D3E2B;border:2.5px solid #B7DE47;border-radius:30px;padding:8px 18px;font-weight:600;font-size:23px;box-shadow:0 10px 24px rgba(0,0,0,.35)}
.tit{left:64px;font-size:64px}
.fluxo{position:absolute;left:64px;right:64px;display:grid;grid-template-columns:1fr 44px 1fr 44px 1fr;align-items:start;text-align:center}
.fluxo .pa{display:flex;flex-direction:column;align-items:center}
.fluxo .ic{width:96px;height:96px;border-radius:24px;background:#B7DE47;display:flex;align-items:center;justify-content:center;margin-bottom:14px}
.fluxo b{font-size:26px;line-height:1.2}.fluxo span{font-size:20px;color:rgba(255,255,255,.8);margin-top:4px;line-height:1.3}
.fluxo .se{color:#B7DE47;font-size:40px;font-weight:700;margin-top:26px}
.preco{position:absolute;left:64px;right:64px;display:flex;justify-content:space-between;align-items:center;background:rgba(5,30,20,.6);border:2px solid rgba(183,222,71,.45);border-radius:20px;padding:22px 28px}
.preco p{font-size:22px;color:rgba(255,255,255,.85)}.preco p b{display:block;font-size:40px;color:#B7DE47;line-height:1.1}
.preco .sep{width:2px;height:80px;background:rgba(183,222,71,.3)}
.zap{position:absolute;left:64px}.zap p{font-size:24px;color:rgba(255,255,255,.85)}.zap b{display:block;font-size:58px;line-height:1.1}
"""

IC_ARQ = '<svg width="52" height="60" viewBox="0 0 26 30" fill="none" stroke="#0D3E2B" stroke-width="2.4" stroke-linejoin="round"><path d="M3 2h13l7 7v19H3z"/><path d="M16 2v7h7"/><text x="13" y="23" font-family="Poppins" font-weight="700" font-size="6.5" fill="#0D3E2B" stroke="none" text-anchor="middle">KML</text></svg>'
IC_BASES = '<svg width="58" height="58" viewBox="0 0 24 24" fill="none" stroke="#0D3E2B" stroke-width="2" stroke-linejoin="round"><path d="M12 3l9 4.5-9 4.5-9-4.5z"/><path d="M3 12l9 4.5 9-4.5"/><path d="M3 16.5l9 4.5 9-4.5"/></svg>'
IC_PDF = '<svg width="52" height="60" viewBox="0 0 26 30" fill="none" stroke="#0D3E2B" stroke-width="2.4" stroke-linejoin="round"><path d="M3 2h13l7 7v19H3z"/><path d="M16 2v7h7"/><circle cx="9" cy="15" r="2" fill="#0D3E2B"/><circle cx="9" cy="21" r="2" fill="#0D3E2B"/><path d="M13 15h6M13 21h6"/></svg>'

FLUXO = f"""<div class="pa"><div class="ic">{IC_ARQ}</div><b>Envie o KML</b><span>ou o KMZ da fazenda</span></div><div class="se">→</div>
<div class="pa"><div class="ic">{IC_BASES}</div><b>Cruzamos as bases</b><span>oficiais e o satélite</span></div><div class="se">→</div>
<div class="pa"><div class="ic">{IC_PDF}</div><b>Laudo em PDF</b><span>com parecer em semáforo</span></div>"""

TAGS = [("INCRA · SIGEF", 70, 205), ("CAR e CEFIR", 760, 150), ("Embargos", 80, 430), ("Desmatamento", 790, 380), ("Safras por satélite", 80, 540)]


def arte():
    W, H = 1080, 1350
    hero = lente("wa", 1080, 680, 540, 330, 230, vb_scale=1.15, tx=-150, ty=-150)
    tags = "".join(f'<div class="tag" style="left:{x}px;top:{y}px">{t}</div>' for t, x, y in TAGS)
    corpo = f"""
<div class="hero">{hero}</div><div class="fade" style="top:430px"></div>{tags}
<div class="selo" style="left:64px;top:52px">ECOKMZ</div>
<div class="tit" style="top:640px"><span class="l1">O laudo da fazenda,</span><br><span class="l2">a partir do KML.</span></div>
<div class="fluxo" style="top:836px">{FLUXO}</div>
<div class="preco" style="top:1060px"><p>Pré-análise<b>sem custo</b></p><div class="sep"></div><p>A partir de<b>R$ 250</b></p><div class="sep"></div><p>por área, para<b>imóveis na Bahia</b></p></div>
<div class="zap" style="top:1198px"><p>Fale com a Ecoplan no WhatsApp</p><b>(77) 99971-4185</b></div>
<img class="logo" src="{LOGO}" style="bottom:52px">"""
    return ("whatsapp-ecokmz-arte", W, H, pagina(W, H, corpo, CSS, seed=171))


# ---------------------------------------------------------------- vídeo de 8 s
DUR, FPS = 8.0, 30
FR = OUT / "wa_frames"


def janela(nome, t1, t2, dy=40, fade=0.3, escala=False):
    p = lambda t: max(0, min(100, t / DUR * 100))
    ent = "scale(.6)" if escala else f"translateY({dy}px)"
    k = [f"0%{{opacity:0;transform:{ent}}}", f"{p(t1):.3f}%{{opacity:0;transform:{ent}}}",
         f"{p(t1+fade):.3f}%{{opacity:1;transform:none}}"]
    if t2 < DUR:
        k += [f"{p(t2):.3f}%{{opacity:1;transform:none}}", f"{p(t2+fade):.3f}%{{opacity:0;transform:none}}", "100%{opacity:0}"]
    else:
        k += ["100%{opacity:1;transform:none}"]
    return f"@keyframes {nome}{{{''.join(k)}}}.{nome}{{animation:{nome} {DUR}s linear both}}"


def video_html():
    W, H = 1080, 1920
    css = CSS + """
.logo-top{position:absolute;left:58px;top:70px;width:200px}
.t{position:absolute;left:64px;top:400px;font-size:74px;font-weight:700;line-height:1.16;letter-spacing:-.5px;width:950px}
.t span{display:inline-block;padding:2px 16px 4px;margin:0 0 6px -16px}
.t .l1{background:rgba(5,30,20,.72)}.t .l2{background:#B7DE47;color:#0D3E2B}
.mapa{position:absolute;left:0;top:680px}
.arq{position:absolute;left:340px;top:930px;width:400px;height:470px;border-radius:30px;background:#B7DE47;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#0D3E2B;box-shadow:0 30px 60px rgba(0,0,0,.4)}
.arq b{font-size:44px;margin-top:20px}
.pdf{position:absolute;left:300px;top:820px;width:480px;height:620px;border-radius:30px;background:#fbfbf6;color:#173a2a;padding:44px 40px;box-shadow:0 30px 60px rgba(0,0,0,.4)}
.pdf h4{font-size:34px}.pdf small{font-size:22px;color:#5d6f63}
.pdf li{list-style:none;display:flex;align-items:center;gap:18px;font-size:28px;font-weight:600;padding:22px 0;border-top:2px solid #e6e9df}
.pdf li i{width:30px;height:30px;border-radius:50%}
.pdf .tagpdf{position:absolute;right:-26px;top:-26px;background:#d9553b;color:#fff;font-weight:700;font-size:28px;padding:10px 18px;border-radius:14px}
.fim{position:absolute;left:64px;top:740px;width:950px}
.fim .a{font-size:40px;color:rgba(255,255,255,.88)}.fim .a b{display:block;font-size:120px;color:#B7DE47;line-height:1.05}
.fim .z{font-size:32px;margin-top:70px;color:rgba(255,255,255,.88)}.fim .z b{display:block;font-size:80px;color:#fff;line-height:1.1}
.nota{position:absolute;left:64px;top:1640px;font-size:24px;color:rgba(255,255,255,.75)}
.lupa-c{animation:lupa 8s ease-in-out both}
@keyframes lupa{0%{transform:translate(-120px,40px)}30%{transform:translate(-120px,40px)}55%{transform:translate(110px,-30px)}100%{transform:translate(110px,-30px)}}
"""
    tags_v = [("INCRA · SIGEF", 70, 720), ("CAR e CEFIR", 720, 760), ("Embargos", 90, 1300), ("Desmatamento", 700, 1270), ("Safras por satélite", 580, 1410)]
    anim = [janela("q1", 0.1, 2.2), janela("a1", 0.5, 2.2, escala=True), janela("q2", 2.55, 4.7), janela("mp", 2.45, 4.7, dy=0),
            janela("q3", 5.05, 6.4), janela("pd", 5.1, 6.4, dy=120), janela("q4", 6.75, DUR), janela("fm", 6.8, DUR)]
    tags = ""
    for i, (t, x, y) in enumerate(tags_v):
        anim.append(janela(f"g{i}", 2.8 + i * 0.3, 4.7, escala=True, fade=0.25))
        tags += f'<div class="tag g{i}" style="left:{x}px;top:{y}px;font-size:30px;padding:10px 22px">{t}</div>'
    mapa = lente("wv", 1080, 820, 540, 410, 300, vb_scale=1.3, tx=-240, ty=-180)
    corpo = f"""
<img class="logo-top" src="{LOGO}">
<div class="selo" style="left:64px;top:300px">ECOKMZ</div>
<div class="t q1"><span class="l1">Vai negociar</span><br><span class="l1">uma fazenda?</span><br><span class="l2">Envie o KML.</span></div>
<div class="arq a1">{IC_ARQ.replace('width="52" height="60"', 'width="170" height="196"')}<b>fazenda.kml</b></div>
<div class="t q2"><span class="l1">Cruzamos a área com</span><br><span class="l2">as bases oficiais.</span></div>
<div class="mapa mp">{mapa}</div>{tags}
<div class="t q3"><span class="l1">Você recebe</span><br><span class="l2">o laudo em PDF.</span></div>
<div class="pdf pd"><span class="tagpdf">PDF</span><h4>Laudo ECOKMZ</h4><small>Parecer em semáforo</small><ul style="margin-top:24px">
<li><i style="background:#3aa356"></i>Fundiário</li><li><i style="background:#3aa356"></i>Restrições legais</li><li><i style="background:#F0B43C"></i>Passivo ambiental</li><li><i style="background:#3aa356"></i>Aptidão agrícola</li></ul></div>
<div class="t q4"><span class="l1">Pré-análise</span><br><span class="l2">sem custo.</span></div>
<div class="fim fm"><p class="a">A partir de<b>R$ 250</b>por área</p><p class="z">WhatsApp da Ecoplan<b>(77) 99971-4185</b></p></div>
<p class="nota fm">Por enquanto, para imóveis na Bahia.</p>"""
    return pagina(W, H, corpo, css + "".join(anim), seed=181)


def video():
    from playwright.sync_api import sync_playwright
    if FR.exists():
        shutil.rmtree(FR)
    FR.mkdir()
    f = OUT / "wa_video.html"
    f.write_text(video_html(), encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto(f"file://{f}")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        for i in range(int(DUR * FPS)):
            pg.evaluate("t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; })", i / FPS * 1000)
            pg.screenshot(path=str(FR / f"f{i:04d}.jpg"), type="jpeg", quality=93)
        b.close()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(FR / "f%04d.jpg"),
                    "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-r", str(FPS),
                    "-c:a", "aac", "-b:a", "96k", "-shortest", "-movflags", "+faststart",
                    str(OUT / "whatsapp-ecokmz-video.mp4")], check=True)


if __name__ == "__main__":
    import sys
    if "arte" in sys.argv or len(sys.argv) == 1:
        render([arte()])
    if "video" in sys.argv or len(sys.argv) == 1:
        video()
