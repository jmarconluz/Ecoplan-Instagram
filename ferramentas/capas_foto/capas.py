"""Capas com foto real (alternância foto e arte no feed, pedido do dono da conta em 02/12/2026).

A foto ocupa a parte de cima, limpa (só o selo); o título entra na faixa de transição para o
verde-escuro, no padrão das peças da Ecoplan (Poppins, #0D3E2B, #B7DE47, logo sem fundo).
Uso: python3 capas.py [nome ...]   (fotos em FOTOS; saída em OUT)
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "campanhas/ecokmz/fonte"))
from common import contornos, CSS_BASE, LOGO  # noqa: E402

FOTOS = pathlib.Path("/home/claude/fotos_site")
OUT = pathlib.Path("/home/claude/capas_foto")
OUT.mkdir(exist_ok=True)

CSS = """
.foto{position:absolute;left:0;top:0;width:100%;background-size:cover;background-repeat:no-repeat}
.foto:after{content:'';position:absolute;inset:0;
 background:linear-gradient(to bottom,rgba(6,30,20,.55) 0,rgba(6,30,20,0) 190px,rgba(13,62,43,0) 62%,#0D3E2B 100%)}
.tit{left:64px}
.sub{position:absolute;left:64px;right:64px;font-size:27px;line-height:1.45;color:rgba(255,255,255,.9)}
.chips{position:absolute;left:64px;right:64px;display:flex;gap:14px;flex-wrap:wrap}
.chip{border:2px solid rgba(183,222,71,.75);font-weight:600;font-size:23px;padding:9px 20px;border-radius:40px}
.chip b{color:#B7DE47}
.arr{position:absolute;left:64px;bottom:58px;font-size:22px;font-weight:600;color:#fff}
.arr span{color:#B7DE47}
.nota{position:absolute;left:64px;font-size:20px;color:rgba(255,255,255,.75)}
.cards{position:absolute;left:64px;right:64px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.card{border-radius:18px;padding:20px 24px}
.card small{display:block;font-size:19px;font-weight:600;letter-spacing:1px;text-transform:uppercase}
.card b{display:block;font-size:54px;line-height:1.1;font-weight:700;margin-top:4px}
.card span{display:block;font-size:21px}
.c1{background:#F6F7F0;color:#0D3E2B}.c1 small{color:#4a6b5a}
.c2{background:#B7DE47;color:#0D3E2B}
.tel{position:absolute;left:64px;font-size:40px;font-weight:700;line-height:1.3}
.tel small{display:inline-block;width:178px;font-size:24px;font-weight:500;color:#B7DE47}
.lins{position:absolute;left:64px;right:64px}
.lin{display:grid;grid-template-columns:232px 1fr;align-items:center;padding:16px 0;border-bottom:1px solid rgba(255,255,255,.16)}
.lin:last-child{border-bottom:0}
.lin .k{font-size:60px;font-weight:700;color:#B7DE47;line-height:1}
.lins.num .lin{grid-template-columns:92px 1fr}
.lins.num .k{width:62px;height:62px;border-radius:50%;background:#B7DE47;color:#0D3E2B;font-size:32px;
 display:flex;align-items:center;justify-content:center}
.lin b{display:block;font-size:33px;font-weight:500;line-height:1.2}
.lin span{display:block;font-size:24px;color:rgba(255,255,255,.86);line-height:1.35;margin-top:3px}
.barra{position:absolute;left:64px;right:64px;background:#B7DE47;color:#0D3E2B;font-weight:700;font-size:25px;
 padding:15px 24px;border-radius:10px}
.rod{max-width:750px}
"""


def pagina(w, h, foto, pos, foto_h, corpo, seed=11):
    base = CSS_BASE.replace("__W__", str(w)).replace("__H__", str(h))
    url = (FOTOS / foto).as_uri()
    return (f"<!DOCTYPE html><html lang='pt-BR'><head><meta charset='utf-8'><style>{base}{CSS}</style></head>"
            f"<body>{contornos(w, h, seed)}"
            f"<div class='foto' style=\"height:{foto_h}px;background-image:url('{url}');background-position:{pos}\"></div>"
            f"{corpo}<img class='logo' src='{LOGO}'></body></html>")


def tit(top, linhas, tam=64):
    sp = "<br>".join(f"<span class='{c}'>{t}</span>" for c, t in linhas)
    return f"<div class='tit' style='top:{top}px;font-size:{tam}px'>{sp}</div>"


def linhas(top, itens, num=False):
    """Linhas de informação (chave em destaque, título e apoio) das imagens únicas com foto."""
    ls = "".join(f"<div class='lin'><div class='k'>{k}</div><div><b>{t}</b><span>{d}</span></div></div>"
                 for k, t, d in itens)
    return f"<div class='lins{' num' if num else ''}' style='top:{top}px'>{ls}</div>"


ARR = "<p class='arr'>Arraste para o lado <span>→</span></p>"

PECAS = {
    # 03/12 – ECOKMZ, capa do carrossel
    "ecokmz-capa": (1080, 1350, "colheita-soja.webp", "58% 50%", 900, f"""
<div class="selo" style="left:64px;top:58px">Novo · ECOKMZ</div>
<div class="cont"><b>1</b>/5</div>
{tit(742, [("l1", "Envie o KML e receba"), ("l2", "a fazenda analisada.")])}
<p class="sub" style="top:922px">Laudo analítico do imóvel rural, feito com as bases oficiais e as imagens de satélite.</p>
<div class="chips" style="top:1036px"><span class="chip">Pré-análise <b>sem custo</b></span><span class="chip">A partir de <b>R$ 250</b> por área</span></div>
<p class="nota" style="top:1128px">Por enquanto, para imóveis na Bahia.</p>
{ARR}"""),
    # 06/12 – capa do Reel do ECOKMZ
    "ecokmz-reel-capa": (1080, 1920, "soja.webp", "50% 50%", 1040, f"""
<div class="selo" style="left:64px;top:250px">ECOKMZ · Análise de fazendas</div>
{tit(930, [("l1", "Antes de assinar,"), ("l2", "envie o KML.")], 76)}
<p class="sub" style="top:1142px">O laudo da fazenda em PDF no seu e-mail, com as bases oficiais e as imagens de satélite.</p>
<div class="chips" style="top:1282px"><span class="chip">Pré-análise <b>sem custo</b></span><span class="chip">A partir de <b>R$ 250</b> por área</span></div>"""),
    # 11/12 – topografia, capa do carrossel
    "topografia-capa": (1080, 1350, "pivo-aereo.webp", "50% 30%", 900, f"""
<div class="selo" style="left:64px;top:58px">Topografia</div>
<div class="cont"><b>1</b>/5</div>
{tit(712, [("l1", "Antes do pivô, da estrada"), ("l1", "e da barragem,"), ("l2", "vem a topografia.")], 60)}
<p class="sub" style="top:968px">Levantamento planialtimétrico e projetos com responsável técnico e ART.</p>
<div class="chips" style="top:1086px"><span class="chip"><b>11 de dezembro</b>, Dia do Engenheiro</span></div>
{ARR}"""),
    # 18/12 – comunicado de recesso (imagem única)
    "recesso-arte": (1080, 1350, "sorgo.webp", "50% 45%", 640, """
<div class="selo" style="left:64px;top:58px">Comunicado</div>
<div class='tit' style='top:508px;font-size:66px'><span class='l1'>Recesso de</span><br><span class='l2'>fim de ano.</span></div>
<div class="cards" style="top:712px">
 <div class="card c1"><small>Atendimento até</small><b>18/12</b><span>sexta-feira</span></div>
 <div class="card c2"><small>Retorno</small><b>04/01</b><span>segunda-feira, 2027</span></div>
</div>
<p class="sub" style="top:912px;font-size:30px;font-weight:600;color:#fff">Obrigado pela parceria em 2026.</p>
<p class="tel" style="top:1010px"><small>Telefone</small>(77) 3611-2464</p>
<p class="tel" style="top:1066px"><small>WhatsApp</small>(77) 99971-4185</p>"""),
    # 27/12 – virada de ano, capa do carrossel
    "virada-capa": (1080, 1350, "milho.webp", "68% 50%", 900, f"""
<div class="selo" style="left:64px;top:58px">Agenda do Oeste</div>
<div class="cont"><b>1</b>/4</div>
{tit(742, [("l1", "Virada de ano no campo:"), ("l2", "quatro datas para anotar.")], 60)}
<div class="chips" style="top:930px"><span class="chip"><b>31/12</b> soja</span><span class="chip"><b>04/01</b> SEIA e crédito rural</span><span class="chip"><b>15/01</b> Adab</span></div>
{ARR}"""),
    # 30/12 – capa do Reel institucional
    "institucional-reel-capa": (1080, 1920, "milheto.webp", "50% 38%", 1060, f"""
<div class="selo" style="left:64px;top:250px">Regularização completa</div>
{tit(900, [("l1", "Regularização completa"), ("l1", "do seu imóvel,"), ("l2", "do cartório ao campo.")], 66)}
<p class="sub" style="top:1166px">Receita, Incra, cartório, Inema e Ibama. Mais de 35 anos no Oeste Baiano.</p>"""),
    # 02/01 – lei antidesmatamento da União Europeia, capa do carrossel
    "eudr-capa": (1080, 1350, "colheita-soja-linhas.jpg", "42% 50%", 900, f"""
<div class="selo" style="left:64px;top:58px">Agenda do Oeste</div>
<div class="cont"><b>1</b>/3</div>
{tit(672, [("l1", "Lei antidesmatamento"), ("l1", "da União Europeia"), ("l2", "já está em aplicação.")], 60)}
<div class="chips" style="top:948px"><span class="chip">Origem: <b>área de produção</b></span><span class="chip">Destino: <b>União Europeia</b></span></div>
<p class="nota" style="top:1040px;font-size:25px;color:#fff">Em aplicação desde 30/12/2026.</p>
{ARR}"""),
    # 08/01 – ANA, declaração de uso da água (imagem única)
    "ana-arte": (1080, 1350, "rio-aereo.jpg", "50% 45%", 680, f"""
<div class="selo" style="left:64px;top:58px">Agenda do Oeste</div>
{tit(468, [("l1", "Outorga da ANA: a declaração"), ("l2", "de uso da água vai até 31/01.")], 54)}
<p class="sub" style="top:638px;font-size:25px">DURH 2027, com os dados do ano-base 2026.</p>
{linhas(692, [("1", "Quem declara", "Quem capta água de rio federal, como o São Francisco, nos casos previstos pela ANA."),
              ("2", "O que informar", "O volume de água captado em cada mês de 2026."),
              ("3", "Onde enviar", "Na plataforma Águas Brasil, da ANA.")], num=True)}
<p class="barra" style="top:1098px">O envio da declaração é feito de 1º a 31 de janeiro.</p>
<p class="rod">Fonte: ANA (gov.br); Resolução ANA nº 188/2024, art. 6º, § 1º.</p>"""),
    # 14/01 – Ibama, RAPP (imagem única)
    "rapp-arte": (1080, 1350, "silos-caminhoes.jpg", "46% 60%", 680, f"""
<div class="selo" style="left:64px;top:58px">Agenda do Oeste</div>
{tit(486, [("l1", "Ibama: o relatório anual"), ("l2", "abre em 1º de fevereiro.")], 58)}
{linhas(686, [("1º/02", "Abre o prazo do RAPP", "O relatório anual de atividades do Ibama."),
              ("31/03", "Termina o prazo", "Com os dados de 1º/01 a 31/12/2026."),
              ("TCFA", "Quem entrega", "Pessoas e empresas sujeitas à taxa.")])}
<p class="barra" style="top:1088px">A entrega é feita no Portal de Serviços do Ibama.</p>
<p class="rod">Fonte: Ibama (gov.br); Lei nº 6.938/1981, art. 17-C.</p>"""),
    # 20/01 – algodão, janela de semeadura (imagem única)
    "algodao-arte": (1080, 1350, "algodao-campo.jpg", "50% 62%", 680, f"""
<div class="selo" style="left:64px;top:58px">Agenda do Oeste</div>
{tit(470, [("l1", "Algodão: a semeadura"), ("l2", "no Oeste vai até 10/02.")], 58)}
<p class="sub" style="top:640px;font-size:25px">Em 20/01, faltam 21 dias para o fim da janela.</p>
{linhas(694, [("21/11", "Início da semeadura", "Depois do vazio sanitário."),
              ("10/02", "Fim da semeadura", "Data-limite no Oeste da Bahia."),
              ("Adab", "Quem define o calendário", "Portaria nº 77/2025, de controle do bicudo.")])}
<p class="barra" style="top:1092px">Calendário mantido para a safra 2026/27.</p>
<p class="rod">Fonte: Adab, Portaria nº 77/2025; Abapa, 29/01/2026.</p>"""),
}


def render(nomes):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome",
                              args=["--no-sandbox", "--allow-file-access-from-files"])
        for n in nomes:
            w, h, foto, pos, fh, corpo = PECAS[n]
            f = OUT / f"{n}.html"
            f.write_text(pagina(w, h, foto, pos, fh, corpo), encoding="utf-8")
            pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            pg.goto(f.as_uri())
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT / f"{n}.jpg"), type="jpeg", quality=92)
            pg.close()
        b.close()


if __name__ == "__main__":
    render(sys.argv[1:] or list(PECAS))
