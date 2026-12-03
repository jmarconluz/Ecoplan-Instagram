"""Stories e artes do Google da campanha ECOKMZ."""
from common import *
from cena import *

CSS_ST = """
.tit{left:64px;font-size:70px}
.lst{position:absolute;left:64px;list-style:none}
.lst li{display:flex;gap:18px;align-items:center;margin-bottom:26px;font-size:30px;font-weight:600;line-height:1.25}
.lst li i{width:56px;height:56px;border-radius:50%;background:#B7DE47;flex:none;display:flex;align-items:center;justify-content:center;color:#0D3E2B;font-style:normal;font-weight:700;font-size:30px}
.lst li small{display:block;font-weight:400;font-size:22px;color:rgba(255,255,255,.8)}
.zap{position:absolute;left:64px}
.zap p{font-size:28px;color:rgba(255,255,255,.88)}
.zap b{display:block;font-size:58px;line-height:1.12;font-weight:700}
.zap b small{display:inline-block;width:225px;font-size:28px;font-weight:500;color:#B7DE47;letter-spacing:.5px}
.site{position:absolute;left:64px}
.site p{font-size:27px;color:rgba(255,255,255,.9);margin-bottom:10px}
.site b{display:inline-block;background:#B7DE47;color:#0D3E2B;font-weight:700;font-size:35px;padding:10px 20px 11px;border-radius:12px;letter-spacing:.2px}
.logo-top{position:absolute;left:58px;top:70px;width:200px}
.fone{position:absolute;width:440px;height:860px;border-radius:58px;background:#081c13;padding:16px;
 box-shadow:0 40px 80px rgba(0,0,0,.5),0 0 0 3px rgba(183,222,71,.35)}
.tela{width:100%;height:100%;border-radius:44px;background:#f3f5ee;overflow:hidden;color:#173a2a;position:relative}
.tela .bar{background:#0D3E2B;color:#fff;padding:46px 24px 18px;font-weight:700;font-size:22px}
.tela .bar small{display:block;color:#B7DE47;font-size:15px;font-weight:600;letter-spacing:1px;text-transform:uppercase}
.tela .mp{margin:18px 18px 0;border-radius:18px;overflow:hidden;height:300px}
.arq{margin:16px 18px 0;background:#fff;border-radius:14px;padding:14px 16px;display:flex;gap:12px;align-items:center;box-shadow:0 2px 8px rgba(0,0,0,.06)}
.arq .fi{width:42px;height:50px;border-radius:6px;background:#e6efcf;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;color:#0D3E2B}
.arq b{font-size:19px;display:block}.arq span{font-size:15px;color:#5d6f63}
.arq .ok{margin-left:auto;width:30px;height:30px;border-radius:50%;background:#3aa356;color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:18px}
.nums{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:14px 18px 0}
.nums div{background:#fff;border-radius:14px;padding:12px 14px}
.nums b{display:block;font-size:30px;color:#0D3E2B}.nums span{font-size:15px;color:#5d6f63}
.btn{position:absolute;left:18px;right:18px;bottom:26px;background:#0D3E2B;color:#fff;text-align:center;font-weight:600;font-size:20px;padding:16px;border-radius:14px}
"""


def story1():
    W, H = 1080, 1920
    mapa = svg_fazenda("s1", 380, 300, vb="40 30 1120 840", rotulo=False, larg=8)
    tela = f"""<div class="tela"><div class="bar"><small>ECOKMZ</small>Enviar KML ou KMZ</div>
<div class="mp">{mapa}</div>
<div class="arq"><div class="fi">KML</div><div><b>fazenda.kml</b><span>lido no navegador</span></div><div class="ok">✓</div></div>
<div class="nums"><div><b>1</b><span>área</span></div><div><b>312 ha</b><span>no perímetro</span></div></div>
<div class="btn">Enviar para a pré-análise</div></div>"""
    corpo = f"""
<img class="logo-top" src="{LOGO}">
<div class="selo" style="left:64px;top:236px">Novo · ECOKMZ</div>
<div class="tit" style="top:316px"><span class="l1">O laudo da fazenda</span><br><span class="l2">pelo KML.</span></div>
<div class="fone" style="left:575px;top:520px;transform:rotate(4deg) scale(.86);transform-origin:top center">{tela}</div>
<ul class="lst" style="top:672px;width:470px">
<li><i>1</i><span>Pré-análise<small>sem custo</small></span></li>
<li><i>2</i><span>A partir de R$ 250<small>por área</small></span></li>
<li><i>3</i><span>Laudo em PDF<small>no seu e-mail</small></span></li>
</ul>
<div class="site" style="top:1300px"><p>Envie o KML direto no site</p><b>ecoplanambiental.com.br/#enviar-kml</b></div>
<div class="zap" style="top:1432px"><p>Fale com a Ecoplan</p><b><small>Telefone</small>(77) 3611-2464</b><b><small>WhatsApp</small>(77) 99971-4185</b></div>
<p class="rod" style="bottom:270px;font-size:22px;max-width:950px">Por enquanto, para imóveis na Bahia. Tela com dados de exemplo.</p>"""
    return ("story-lancamento", W, H, pagina(W, H, corpo, CSS_ST, seed=101))


def story2():
    W, H = 1080, 1920
    css = CSS_ST + """
.qs{position:absolute;left:64px;right:130px;list-style:none}
.qs li{background:rgba(5,30,20,.6);border:2px solid rgba(183,222,71,.4);border-radius:20px;padding:24px 26px 22px 98px;margin-bottom:20px;position:relative;font-size:31px;font-weight:600;line-height:1.28}
.qs li::before{content:"?";position:absolute;left:24px;top:22px;width:54px;height:54px;border-radius:50%;background:#F0B43C;color:#0D3E2B;font-weight:700;font-size:32px;display:flex;align-items:center;justify-content:center}
.qs li small{display:block;font-size:22px;font-weight:400;color:rgba(255,255,255,.75);margin-top:4px}
"""
    qs = [("A área bate com o INCRA e com o CAR?", "SIGEF, CAR e o seu KML, comparados"),
          ("Tem embargo ou auto de infração?", "Ibama, ICMBio e, na Bahia, o Inema"),
          ("Houve desmatamento depois de 2008?", "Histórico ano a ano, por satélite"),
          ("O que a terra produziu nas últimas safras?", "Uso do solo nas três últimas safras")]
    li = "".join(f"<li>{a}<small>{b}</small></li>" for a, b in qs)
    corpo = f"""
<img class="logo-top" src="{LOGO}">
<div class="selo" style="left:64px;top:236px">ECOKMZ</div>
<div class="tit" style="top:316px"><span class="l1">Vai comprar a fazenda?</span><br><span class="l2">Antes, envie o KML.</span></div>
<ul class="qs" style="top:560px">{li}</ul>
<div class="site" style="top:1146px"><p>Envie o KML direto no site</p><b>ecoplanambiental.com.br/#enviar-kml</b></div>
<div class="zap" style="top:1300px"><p>O laudo responde. Fale com a Ecoplan</p><b><small>Telefone</small>(77) 3611-2464</b><b><small>WhatsApp</small>(77) 99971-4185</b></div>
<p class="rod" style="bottom:300px;font-size:22px">Por enquanto, para imóveis na Bahia. A partir de R$ 250 por área.</p>"""
    return ("story-reel", W, H, pagina(W, H, corpo, css, seed=133))


CSS_G = """
.gsel{position:absolute;left:64px;top:132px;background:#B7DE47;color:#0D3E2B;font-weight:700;font-size:19px;letter-spacing:1px;text-transform:uppercase;padding:8px 14px;border-radius:7px}
.gt{position:absolute;left:64px;top:196px;font-size:50px;font-weight:700;line-height:1.18;letter-spacing:-.4px}
.gt span{display:inline-block;padding:1px 12px 3px;margin:0 0 6px -12px}
.gt .l1{background:rgba(5,30,20,.72)}.gt .l2{background:#B7DE47;color:#0D3E2B}
.ga{position:absolute;left:64px;width:540px;font-size:22px;line-height:1.5;color:rgba(255,255,255,.88)}
.glogo{position:absolute;left:62px;top:660px;width:200px}
.card{position:absolute;left:660px;top:128px;width:476px;height:644px;border-radius:24px;overflow:hidden;background:#082a1c;box-shadow:0 20px 50px rgba(0,0,0,.35)}
.card .lg{position:absolute;left:30px;bottom:26px;list-style:none;font-size:19px;font-weight:600}
.card .lg li{display:flex;align-items:center;gap:10px;margin-top:8px}
.card .lg i{width:12px;height:12px;border-radius:50%;background:#B7DE47}
"""


def google1():
    W, H = 1200, 900
    arte = camadas("g1", 476, 470, cx=232, base_y=330, s=0.245, gap=62, rotulos=False)
    corpo = f"""
<div class="gsel">Novo · ECOKMZ</div>
<div class="gt"><span class="l1">Envie o KML e</span><br><span class="l1">receba a fazenda</span><br><span class="l2">analisada.</span></div>
<p class="ga" style="top:468px">Laudo do imóvel rural com INCRA, CAR, embargos, desmatamento e safras por satélite. A partir de R$ 250 por área.</p>
<img class="glogo" src="{LOGO}">
<div class="card">{contornos(476, 644, 5)}<div style="position:absolute;left:0;top:40px">{arte}</div>
<ul class="lg"><li><i></i>INCRA (SIGEF) e CAR</li><li><i></i>Embargos e desmatamento</li><li><i></i>Safras por satélite</li><li><i></i>Seu KML</li></ul></div>"""
    return ("google-lancamento", W, H, pagina(W, H, corpo, CSS_G, seed=12))


def google2():
    W, H = 1200, 900
    css = CSS_G + CSS_LAUDO + ".card .laudo{position:absolute;left:28px;top:30px;transform:scale(.7);transform-origin:top left}"
    corpo = f"""
<div class="gsel">ECOKMZ</div>
<div class="gt"><span class="l1">Antes de comprar</span><br><span class="l1">a fazenda,</span><br><span class="l2">envie o KML.</span></div>
<p class="ga" style="top:468px">O laudo mostra o que as bases oficiais registram sobre a área, com parecer em semáforo. Pré-análise sem custo.</p>
<img class="glogo" src="{LOGO}">
<div class="card">{contornos(476, 644, 9)}{laudo(600)}</div>"""
    return ("google-reel", W, H, pagina(W, H, corpo, css, seed=44))


if __name__ == "__main__":
    import sys
    sel = sys.argv[1:] or ["story1", "story2", "google1", "google2"]
    render([globals()[n]() for n in sel])
