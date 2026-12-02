"""Reel de 15 s da campanha ECOKMZ (1080 x 1920, 30 fps), animado em HTML e gravado quadro a quadro."""
import subprocess, shutil
from common import *
from cena import *

W, H, DUR, FPS = 1080, 1920, 15.0, 30
FR = OUT / "reel_frames"

def janela(nome, t1, t2, dy=40, fade=0.4):
    """Elemento visível de t1 a t2 (s), com entrada subindo e saída em fade."""
    p = lambda t: max(0, min(100, t / DUR * 100))
    k = [f"0%{{opacity:0;transform:translateY({dy}px)}}",
         f"{p(t1):.3f}%{{opacity:0;transform:translateY({dy}px)}}",
         f"{p(t1+fade):.3f}%{{opacity:1;transform:none}}"]
    if t2 < DUR:
        k += [f"{p(t2):.3f}%{{opacity:1;transform:none}}", f"{p(t2+fade):.3f}%{{opacity:0;transform:none}}",
              "100%{opacity:0}"]
    else:
        k += ["100%{opacity:1;transform:none}"]
    return (f"@keyframes {nome}{{{''.join(k)}}}"
            f".{nome}{{animation:{nome} {DUR}s linear both}}")

CSS = """
.logo-top{position:absolute;left:58px;top:70px;width:200px}
.t{position:absolute;left:64px;top:330px;font-size:72px;font-weight:700;line-height:1.16;letter-spacing:-.5px;width:900px}
.t span{display:inline-block;padding:2px 16px 4px;margin:0 0 6px -16px}
.t .l1{background:rgba(5,30,20,.72)}.t .l2{background:#B7DE47;color:#0D3E2B}
.mapa{position:absolute;left:64px;top:640px;width:880px;height:660px;border-radius:28px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.45)}
.scan{position:absolute;left:0;right:0;top:-120px;height:120px;background:linear-gradient(180deg,rgba(183,222,71,0),rgba(183,222,71,.35));border-bottom:4px solid #B7DE47}
.chipk{position:absolute;left:520px;top:600px;background:#0D3E2B;border:3px solid #B7DE47;border-radius:40px;padding:12px 26px 12px 22px;font-weight:700;font-size:32px;display:flex;gap:14px;align-items:center;box-shadow:0 14px 30px rgba(0,0,0,.4)}
.rows{position:absolute;left:64px;top:640px;width:880px;list-style:none}
.rows li{display:grid;grid-template-columns:64px 1fr auto;gap:20px;align-items:center;background:rgba(5,30,20,.6);border:2px solid rgba(183,222,71,.35);border-radius:20px;padding:22px 26px;margin-bottom:18px}
.rows i{width:54px;height:54px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:700;font-size:30px;color:#fff}
.rows b{font-size:34px;font-weight:600}.rows span{font-size:24px;color:rgba(255,255,255,.8)}
.ld{position:absolute;left:150px;top:600px}
.fim{position:absolute;left:64px;top:660px;width:900px}
.fim .preco{font-size:40px;color:rgba(255,255,255,.88)}.fim .preco b{display:block;font-size:118px;color:#B7DE47;line-height:1.05}
.fim .pro{font-size:28px;margin-top:20px;color:rgba(255,255,255,.85)}
.fim .cta{margin-top:70px;font-size:34px;font-weight:600;display:flex;align-items:center;gap:16px}
.fim .cta span{background:#B7DE47;color:#0D3E2B;padding:6px 22px;border-radius:12px;font-size:40px;font-weight:700}
.fim .z{font-size:30px;margin-top:18px;color:rgba(255,255,255,.85)}.fim .z b{display:block;font-size:64px;color:#fff;line-height:1.14}.fim .z b small{display:inline-block;width:240px;font-size:30px;font-weight:500;color:#B7DE47}
.nota{position:absolute;left:64px;top:1600px;font-size:22px;color:rgba(255,255,255,.75)}
.kml-linha{stroke-dasharray:100;animation:desenha 15s linear both}
@keyframes desenha{0%{stroke-dashoffset:100}25%{stroke-dashoffset:100}36%{stroke-dashoffset:0}100%{stroke-dashoffset:0}}
.scan{animation:varre 15s linear both}
@keyframes varre{0%{transform:translateY(0)}36%{transform:translateY(0)}45%{transform:translateY(800px)}100%{transform:translateY(800px)}}
"""

def html():
    anim = [janela("q", 0.2, 3.0), janela("t2", 3.2, 6.0), janela("mp", 3.2, 6.0, dy=60), janela("ck", 3.5, 6.0, dy=-120),
            janela("t3", 6.3, 10.2), janela("t4", 10.4, 12.7), janela("lds", 10.5, 12.7, dy=120),
            janela("t5", 12.9, DUR), janela("fims", 13.1, DUR), janela("nt", 6.3, 10.2, dy=0)]
    linhas = [("#3aa356", "✓", "INCRA (SIGEF)", "coincide"), ("#3aa356", "✓", "CAR e CEFIR", "ativo"),
              ("#3aa356", "✓", "Embargos", "nenhum"), ("#F0B43C", "!", "Desmatamento", "alerta a conferir"),
              ("#3aa356", "✓", "Safras por satélite", "3 safras"), ("#3aa356", "✓", "Outorgas do Inema", "consultadas")]
    rows = ""
    for i, (c, s, a, b) in enumerate(linhas):
        anim.append(janela(f"r{i}", 6.7 + i * 0.42, 10.2, dy=30, fade=0.3))
        rows += f'<li class="r{i}"><i style="background:{c}">{s}</i><b>{a}</b><span>{b}</span></li>'
    mapa = (f'<svg width="880" height="660" viewBox="40 30 1120 840" preserveAspectRatio="xMidYMid slice">{defs("rl")}{fazenda("rl")}'
            f'<path fill-rule="evenodd" fill="rgba(4,24,15,.45)" d="M0 0H1200V900H0Z M{POLI_S.replace(" ", " L")}Z"/>'
            f'<polygon class="kml-linha" pathLength="100" points="{POLI_S}" fill="none" stroke="#B7DE47" stroke-width="8" stroke-linejoin="round"/></svg>')
    corpo = f"""
<img class="logo-top" src="{LOGO}">
<div class="selo" style="left:64px;top:236px">ECOKMZ</div>
<div class="t q"><span class="l1">Vai comprar, financiar</span><br><span class="l1">ou arrendar</span><br><span class="l2">uma fazenda?</span></div>
<div class="t t2"><span class="l1">Antes de assinar,</span><br><span class="l2">envie o KML.</span></div>
<div class="mapa mp">{mapa}<div class="scan"></div></div>
<div class="chipk ck"><svg width="30" height="36" viewBox="0 0 30 36"><path d="M3 3h16l8 8v22H3z" fill="none" stroke="#B7DE47" stroke-width="3" stroke-linejoin="round"/></svg>fazenda.kml</div>
<div class="t t3"><span class="l1">A área cruzada com</span><br><span class="l2">as bases oficiais.</span></div>
<ul class="rows">{rows}</ul>
<p class="nota nt">Tela com dados de exemplo.</p>
<div class="t t4"><span class="l1">Laudo em PDF</span><br><span class="l2">no seu e-mail.</span></div>
<div class="ld lds">{laudo(780)}</div>
<div class="t t5"><span class="l1">Pré-análise</span><br><span class="l2">sem custo.</span></div>
<div class="fim fims"><p class="preco">A partir de<b>R$ 250</b>por área</p>
<p class="pro">ECOKMZPRO, com água, energia e irrigação: de R$&nbsp;1.000 a R$&nbsp;2.000.</p>
<p class="cta">Comente <span>KML</span></p><p class="z">ou fale com a Ecoplan<b><small>Telefone</small>(77) 3611-2464</b><b><small>WhatsApp</small>(77) 99971-4185</b></p></div>
<p class="nota fims">Por enquanto, para imóveis na Bahia.</p>"""
    return pagina(W, H, corpo, CSS + CSS_LAUDO + "".join(anim), seed=140)

def gravar():
    from playwright.sync_api import sync_playwright
    if FR.exists():
        shutil.rmtree(FR)
    FR.mkdir()
    f = OUT / "reel.html"
    f.write_text(html(), encoding="utf-8")
    n = int(DUR * FPS)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto(f"file://{f}")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        for i in range(n):
            t = i / FPS * 1000
            pg.evaluate("t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; })", t)
            pg.screenshot(path=str(FR / f"f{i:04d}.jpg"), type="jpeg", quality=93)
        b.close()
    shutil.copy(FR / "f0162.jpg", OUT / "capa.jpg")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(FR / "f%04d.jpg"),
                    "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
                    "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(OUT / "reel.mp4")], check=True)

if __name__ == "__main__":
    gravar()
