"""Telefone fixo primeiro nas três peças de novembro reaproveitadas em dezembro
(arte e Story de 09/12 e Story de 12/12), que ainda traziam só o WhatsApp.
Uso: python3 ferramentas/patch_tel_nov.py   (grava *-v0312.jpg ao lado dos originais)"""
from PIL import Image, ImageDraw, ImageFont

F = "/usr/share/fonts/truetype/google-fonts/Poppins-{}.ttf"
LIMA, BRANCO, VERDE, NOTA = (183, 222, 71), (255, 255, 255), (13, 62, 43), (200, 212, 205)
ft = lambda p, t: ImageFont.truetype(F.format(p), t)


def linhas_contato(d, x, y, tam=42, passo=50, col=175, rot=30):
    fn, fr = ft("Bold", tam), ft("Medium", rot)
    for r, n in [("Telefone", "(77) 3611-2464"), ("WhatsApp", "(77) 99971-4185")]:
        nb, rb = fn.getbbox(n), fr.getbbox(r)
        d.text((x + col, y - nb[1]), n, font=fn, fill=BRANCO)
        d.text((x, y + ((nb[3] - nb[1]) - (rb[3] - rb[1])) / 2 - rb[1]), r, font=fr, fill=LIMA)
        y += passo
    return y


def story_credito():
    p = "2026/11/2026-11-22_story-credito-custeio-investimento/"
    im = Image.open(p + "story.jpg").convert("RGB"); d = ImageDraw.Draw(im)
    fundo = im.getpixel((900, 1600))
    d.rectangle((50, 1350, 760, 1700), fill=fundo)
    fb = ft("Bold", 34)
    l1, l2 = "Responda com CRÉDITO", "ou fale com a Ecoplan"
    w = max(d.textlength(l1, font=fb), d.textlength(l2, font=fb))
    d.rounded_rectangle((72, 1370, 72 + w + 60, 1504), 14, fill=LIMA)
    d.text((102, 1390), l1, font=fb, fill=VERDE); d.text((102, 1436), l2, font=fb, fill=VERDE)
    y = linhas_contato(d, 72, 1534)
    d.text((72, y + 8), "Lei nº 4.829/1965, art. 9º", font=ft("Medium", 24), fill=NOTA)
    im.save(p + "story-v0312.jpg", quality=95)


def story_vegetacao():
    p = "2026/11/2026-11-18_story-supressao-vegetacao/"
    im = Image.open(p + "story.jpg").convert("RGB"); d = ImageDraw.Draw(im)
    fundo = im.getpixel((950, 1320))
    d.rectangle((40, 1292, 900, 1352), fill=fundo)
    d.text((64, 1300), "Planeje com a Ecoplan:", font=ft("Bold", 32), fill=BRANCO)
    linhas_contato(d, 64, 1362)
    im.save(p + "story-v0312.jpg", quality=95)


def arte_credito():
    p = "2026/11/2026-11-17_credito-rural-documentos/"
    im = Image.open(p + "arte.jpg").convert("RGB"); d = ImageDraw.Draw(im)
    painel = im.getpixel((640, 1150))
    d.rounded_rectangle((64, 1132, 684, 1262), 26, fill=painel)      # painel um pouco mais alto
    d.rectangle((64, 1132, 684, 1200), fill=painel)
    linhas_contato(d, 98, 1154, tam=32, passo=44, col=150, rot=27)
    im.save(p + "arte-v0312.jpg", quality=95)


if __name__ == "__main__":
    story_credito(); story_vegetacao(); arte_credito()
