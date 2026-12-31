# Ano Novo 2027 (versão final, 31/12/2026)

O dono da conta reprovou a primeira versão: "Não gostei da mensagem. Do ano passado era uma arte mais bem trabalhada e a mensagem excelente". Esta foi feita no nível da do ano passado, sem copiar.

## O que ele valoriza numa arte de data festiva

- **Mensagem calorosa, dirigida a "você e sua família"**: um desejo, valores em letra grande (fé, paz, saúde, união, fartura), a ideia de semear e colher e a Ecoplan assinando. Frase de efeito sobre o campo, sem desejo a ninguém, não serve.
- **Arte trabalhada em camadas**: céu, letra gigante que some na luz do horizonte, pessoa do campo na frente da letra, lavoura e folhas desfocadas perto da câmera.
- **Pessoa de costas**, sem rosto identificável e sem marca ou personagem na roupa.
- Logo grande e português conferido.

## Como refazer

1. `bash baixar.sh` (fotos e fontes).
2. `python3 cena.py feed 2`, `python3 cena.py story 2` e `python3 cena.py google 2` montam a cena em `arte/cena_*.png`.
3. `python3 foto.py feed 1080 1350 2`, `python3 foto.py story 1080 1920 2` e `python3 foto.py google 1200 900 2` põem o texto. A escala 2 é a de WhatsApp; para o Metricool, reduzir à metade.

O texto fica em `arte/feed.html`, `arte/story.html` e `arte/google.html`. O recorte do produtor está em `homem.webp`; `recorte.py` mostra como foi feito (BiRefNet, do projeto rembg). Precisa de opencv, numpy, Pillow, fonttools e playwright, com o Chrome instalado.

Fotos (Pexels): 13463293 (produtor), 13463274 e 13463300 (céu) e 33786759 (folhas). Já usadas: não repetir.
