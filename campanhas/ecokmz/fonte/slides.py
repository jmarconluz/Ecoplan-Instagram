from common import *
from cena import *

W, H = 1080, 1350
CSS = """
.tit{left:64px;font-size:62px}
.sub{position:absolute;left:64px;font-size:26px;line-height:1.45;color:rgba(255,255,255,.86);max-width:920px}
.chips{position:absolute;left:64px;display:flex;gap:14px;flex-wrap:wrap}
.chip{border:2px solid rgba(183,222,71,.7);color:#fff;font-weight:600;font-size:22px;padding:9px 18px;border-radius:40px}
.chip b{color:#B7DE47}
.itens{position:absolute;left:64px;right:64px;list-style:none}
.itens li{display:grid;grid-template-columns:64px 1fr;gap:22px;align-items:start;padding:20px 0;border-top:1px solid rgba(183,222,71,.18)}
.itens li:first-child{border-top:none}
.ico{width:62px;height:62px;border-radius:50%;background:#B7DE47;display:flex;align-items:center;justify-content:center}
.itens b{display:block;font-size:33px;font-weight:600;line-height:1.2}
.itens span{display:block;font-size:23px;line-height:1.42;color:rgba(255,255,255,.82);margin-top:4px}
.barra{position:absolute;left:64px;right:64px;background:#B7DE47;color:#0D3E2B;font-weight:600;font-size:24px;padding:16px 22px;border-radius:12px}
.tiles{position:absolute;left:64px;top:140px;display:flex;gap:22px}
.tile{width:220px}
.tile .tv{height:150px;border-radius:16px;background:rgba(5,30,20,.55);border:2px solid rgba(183,222,71,.35);display:flex;align-items:center;justify-content:center}
.tile p{font-size:21px;font-weight:600;margin-top:12px}
.tile p small{display:block;font-weight:400;font-size:18px;color:rgba(255,255,255,.7)}
"""

def ico(path):
    return (f'<div class="ico"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#0D3E2B" '
            f'stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">{path}</svg></div>')

I_LIMITE = '<path d="M4 7l8-4 8 5-2 10-9 3z"/><circle cx="4" cy="7" r="1.4" fill="#0D3E2B"/><circle cx="20" cy="8" r="1.4" fill="#0D3E2B"/><circle cx="9" cy="21" r="1.4" fill="#0D3E2B"/>'
I_ESCUDO = '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M12 8v5M12 16.5v.5"/>'
I_ALERTA = '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/>'
I_SAT = '<path d="M5 19c3-1 4-5 7-6s6 1 8-2"/><rect x="3" y="3" width="18" height="18" rx="3"/>'

def mini(conteudo):
    return f'<svg width="196" height="138" viewBox="40 20 1120 860">{conteudo}</svg>'

def capa():
    arte = camadas("c1", 1080, 700, cx=372, base_y=500, s=0.37, gap=84, rot_x=742, fonte=25)
    corpo = f"""
<div style="position:absolute;left:0;top:60px">{arte}</div>
<div class="selo" style="left:64px;top:58px">Novo · ECOKMZ</div>
<div class="cont"><b>1</b>/5</div>
<div class="tit" style="top:770px"><span class="l1">Envie o KML e receba</span><br><span class="l2">a fazenda analisada.</span></div>
<p class="sub" style="top:960px">Laudo analítico do imóvel rural, feito com as bases oficiais e as imagens de satélite.</p>
<div class="chips" style="top:1068px"><span class="chip">Pré-análise <b>sem custo</b></span><span class="chip">A partir de <b>R$ 250</b> por área</span></div>
<p class="rod">Por enquanto, para imóveis na Bahia.<br>Arraste para o lado →</p>
<img class="logo" src="{LOGO}">"""
    return ("slide-1", W, H, pagina(W, H, corpo, CSS, seed=21))

def s2():
    pts = " ".join(f"{x},{y}" for x, y in POLI)
    car = " ".join(f"{x},{y}" for x, y in CAR)
    sq = "".join(f'<rect x="{x-22}" y="{y-22}" width="44" height="44" fill="#fff"/>' for x, y in POLI)
    t1 = mini(f'<polygon points="{pts}" fill="rgba(255,255,255,.1)" stroke="#fff" stroke-width="18" stroke-linejoin="round"/>{sq}')
    t2 = mini(f'<polygon points="{pts}" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="14"/>'
              f'<polygon points="{car}" fill="rgba(183,222,71,.12)" stroke="#B7DE47" stroke-width="16" stroke-dasharray="46 30" stroke-linejoin="round"/>')
    t3 = mini(defs("t3") + f'<polygon points="{pts}" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="14"/>'
              f'<path d="M260 280 L520 220 L580 470 L300 520 Z" fill="url(#t3alerta)" stroke="#F0B43C" stroke-width="14"/>'
              '<circle cx="800" cy="360" r="36" fill="#F0B43C"/>')
    cores = ["#1a9850", "#66bd63", "#a6d96a", "#d9ef8b", "#fee08b", "#66bd63"]
    bl = "".join(f'<rect x="{x}" y="{y}" width="230" height="190" fill="{cores[(i*2+j)%6]}"/>'
                 for i, x in enumerate(range(80, 1160, 240)) for j, y in enumerate(range(40, 900, 200)))
    t4 = mini(defs("t4") + f'<g clip-path="url(#t4dentro)">{bl}</g><polygon points="{pts}" fill="none" stroke="#fff" stroke-width="12"/>')
    tiles = "".join(f'<div class="tile"><div class="tv">{t}</div><p>{a}<small>{b}</small></p></div>' for t, a, b in [
        (t1, "INCRA", "SIGEF"), (t2, "CAR", "e CEFIR"), (t3, "Embargos", "e desmatamento"), (t4, "Satélite", "três safras")])
    corpo = f"""
<div class="selo" style="left:64px;top:58px">O que o laudo confere</div>
<div class="cont"><b>2</b>/5</div>
<div class="tiles">{tiles}</div>
<div class="tit" style="top:430px"><span class="l1">A área cruzada com</span><br><span class="l2">as bases oficiais.</span></div>
<ul class="itens" style="top:632px">
<li>{ico(I_LIMITE)}<div><b>Situação fundiária</b><span>INCRA (SIGEF) e CAR, com a diferença entre os perímetros.</span></div></li>
<li>{ico(I_ESCUDO)}<div><b>Restrições legais</b><span>Unidades de conservação, terras indígenas, quilombos, assentamentos e mineração.</span></div></li>
<li>{ico(I_ALERTA)}<div><b>Passivo ambiental</b><span>Embargos, autos de infração e desmatamento ano a ano.</span></div></li>
<li>{ico(I_SAT)}<div><b>Aptidão agrícola</b><span>Uso do solo nas três últimas safras, relevo, solos e clima.</span></div></li>
</ul>
<p class="rod" style="max-width:640px">Na Bahia, o laudo traz também as outorgas de água e as autorizações de supressão do Inema.</p>
<img class="logo" src="{LOGO}">"""
    return ("slide-2", W, H, pagina(W, H, corpo, CSS, seed=34))

def s3():
    leg = "".join(f'<div class="lg"><i style="background:{c}"></i><p><b>{a}</b>{b}</p></div>' for c, a, b in [
        ("#3aa356", "Verde", "nada encontrado na base"), ("#F0B43C", "Amarelo", "ponto a conferir"), ("#d9553b", "Vermelho", "restrição encontrada")])
    css = CSS + CSS_LAUDO + """
.lgs{position:absolute;left:744px;top:250px;width:290px}
.lg{display:flex;gap:16px;align-items:flex-start;margin-bottom:34px}
.lg i{width:34px;height:34px;border-radius:50%;flex:none;margin-top:4px;box-shadow:0 0 0 6px rgba(255,255,255,.08)}
.lg p{font-size:22px;line-height:1.35;color:rgba(255,255,255,.85)}.lg b{display:block;color:#fff;font-size:26px}
"""
    corpo = f"""
<div class="selo" style="left:64px;top:58px">O resultado</div>
<div class="cont"><b>3</b>/5</div>
<div style="position:absolute;left:64px;top:140px;transform:rotate(-2deg)">{laudo(630, data="")}</div>
<div class="lgs">{leg}</div>
<div class="tit" style="top:902px"><span class="l1">Parecer em semáforo,</span><br><span class="l2">ponto a ponto.</span></div>
<p class="sub" style="top:1092px;max-width:900px;font-size:24px">Cada consulta sai com a fonte e a data, e cada ponto de atenção, com o que conferir.</p>
<p class="rod" style="max-width:660px;font-size:18px">Laudo com dados de exemplo. Alerta e sobreposição são indícios a conferir, não conclusão de irregularidade.</p>
<img class="logo" src="{LOGO}">"""
    return ("slide-3", W, H, pagina(W, H, corpo, css, seed=55))

def s4():
    css = CSS + """
.passos{position:absolute;left:64px;right:64px;top:430px;list-style:none}
.passos li{display:grid;grid-template-columns:96px 1fr;gap:26px;position:relative;padding-bottom:44px}
.passos li:not(:last-child)::before{content:"";position:absolute;left:47px;top:96px;bottom:4px;width:3px;background:rgba(183,222,71,.35)}
.passos .n{width:96px;height:96px;border-radius:50%;border:3px solid #B7DE47;color:#B7DE47;font-weight:700;font-size:46px;display:flex;align-items:center;justify-content:center}
.passos b{display:block;font-size:36px;font-weight:600;margin-top:6px}
.passos span{display:block;font-size:24px;color:rgba(255,255,255,.82);margin-top:4px;line-height:1.4}
"""
    passos = [("Envie o KML ou KMZ", "A página lê o arquivo na hora e mostra as áreas e os hectares."),
              ("Pré-análise, sem custo", "Conferimos quantas áreas o arquivo abrange e informamos o valor."),
              ("PIX com o código do laudo", "Cada laudo tem um código, que identifica o pagamento."),
              ("Laudo em PDF no e-mail", "Confirmado o PIX, o laudo segue para o e-mail do cadastro.")]
    li = "".join(f'<li><div class="n">{i}</div><div><b>{a}</b><span>{b}</span></div></li>' for i, (a, b) in enumerate(passos, 1))
    corpo = f"""
<div class="selo" style="left:64px;top:58px">Como funciona</div>
<div class="cont"><b>4</b>/5</div>
<div class="tit" style="top:168px"><span class="l1">Do arquivo ao laudo,</span><br><span class="l2">em quatro passos.</span></div>
<ol class="passos">{li}</ol>
<div class="barra" style="top:1150px;right:auto">Você só paga depois de saber o valor.</div>
<img class="logo" src="{LOGO}">"""
    return ("slide-4", W, H, pagina(W, H, corpo, css, seed=77))

def s5():
    css = CSS + """
.planos{position:absolute;left:64px;right:64px;top:400px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.plano{border-radius:22px;padding:30px 30px 26px}
.p1{background:rgba(5,30,20,.6);border:2px solid rgba(183,222,71,.55)}
.p2{background:#B7DE47;color:#0D3E2B}
.plano h3{font-size:36px;font-weight:700;letter-spacing:.5px}
.plano .d{font-size:20px;opacity:.85;margin-top:2px;min-height:58px;line-height:1.4}
.plano .v{font-size:40px;font-weight:700;margin-top:16px;line-height:1.1}
.plano .v small{display:block;font-size:20px;font-weight:500;opacity:.85}
.plano ul{list-style:none;margin-top:18px;font-size:20px}
.plano li{display:flex;justify-content:space-between;padding:8px 0;border-top:1px solid rgba(183,222,71,.25)}
.p2 li{border-top-color:rgba(13,62,43,.2)}
.plano .x{font-size:18px;margin-top:14px;line-height:1.4;opacity:.9}
.cta{position:absolute;left:64px;top:1000px}
.cta .c1{display:flex;align-items:center;gap:16px;font-size:28px;font-weight:600}
.cta .k{background:#B7DE47;color:#0D3E2B;padding:6px 20px;border-radius:10px;font-size:34px;font-weight:700}
.cta .c2{font-size:24px;margin-top:16px;color:rgba(255,255,255,.85)}
.cta .f{font-size:46px;font-weight:700;line-height:1.15}
.cta .f small{display:inline-block;width:190px;font-size:24px;font-weight:500;color:#B7DE47;letter-spacing:.5px}
"""
    corpo = f"""
<div class="selo" style="left:64px;top:58px">ECOKMZ · Valores</div>
<div class="cont"><b>5</b>/5</div>
<div class="tit" style="top:168px"><span class="l1">Quanto custa</span><br><span class="l2">o laudo?</span></div>
<div class="planos">
<div class="plano p1"><h3>ECOKMZ</h3><p class="d">Laudo analítico do perímetro</p><p class="v">R$ 250 a R$ 500<small>por área</small></p>
<ul><li>até 500 ha<b>R$ 250</b></li><li>500 a 1.000 ha<b>R$ 350</b></li><li>acima de 1.000 ha<b>R$ 500</b></li></ul>
<p class="x">Fundiário, restrições legais, passivo ambiental e safras por satélite.</p></div>
<div class="plano p2"><h3>ECOKMZPRO</h3><p class="d">Avaliação completa, para quem pensa em irrigar</p><p class="v">R$ 1.000 a R$ 2.000<small>por laudo</small></p>
<ul><li>até 500 ha<b>R$ 1.000</b></li><li>500 a 1.000 ha<b>R$ 1.500</b></li><li>acima de 1.000 ha<b>R$ 2.000</b></li></ul>
<p class="x">Tudo do ECOKMZ, mais água, energia, pivôs e custos em 10 anos.</p></div>
</div>
<div class="cta"><p class="c1">Comente <span class="k">KML</span></p><p class="c2">ou fale com a Ecoplan</p><p class="f"><small>Telefone</small>(77) 3611-2464</p><p class="f"><small>WhatsApp</small>(77) 99971-4185</p></div>
<p class="rod" style="max-width:640px;font-size:18px">Por enquanto, para imóveis na Bahia. O laudo não substitui vistoria, certidões nem parecer jurídico.</p>
<img class="logo" src="{LOGO}">"""
    return ("slide-5", W, H, pagina(W, H, corpo, css, seed=90))

if __name__ == "__main__":
    import sys
    sel = sys.argv[1:] or ["capa", "s2", "s3", "s4", "s5"]
    render([globals()[n]() for n in sel])
