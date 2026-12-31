# Ano Novo 2027 (versão final, 31/12/2026)

O dono da conta reprovou a primeira versão: "Não gostei da mensagem. Do ano passado era uma arte mais bem trabalhada e a mensagem excelente". Uma segunda, com milho, já agradou, mas ele pediu para melhorar mais ("ainda pode melhorar essa arte"). Esta é a terceira e última: soja em linhas até o sol, luz dourada, produtor de camisa branca e chapéu de palha e o 2027 inteiro no céu. É a que está agendada (arquivos -v3112b).

## O que ele valoriza numa arte de data festiva

- **Mensagem calorosa, dirigida a "você e sua família"**: um desejo, valores em letra grande (fé, paz, saúde, união, fartura), a ideia de semear e colher e a Ecoplan assinando. Frase de efeito sobre o campo, sem desejo a ninguém, não serve.
- **Arte trabalhada em camadas**: céu, letra gigante que some na luz do horizonte, pessoa do campo na frente da letra, lavoura e folhas desfocadas perto da câmera.
- **Pessoa de costas**, sem rosto identificável e sem marca ou personagem na roupa.
- Logo grande e português conferido.

## Como refazer

1. `bash baixar.sh` (fotos e fontes).
2. `python3 cena.py feed 2`, `python3 cena.py story 2` e `python3 cena.py google 2` montam a cena em `arte/cena_*.png`.
3. `python3 foto.py feed 1080 1350 2`, `python3 foto.py story 1080 1920 2` e `python3 foto.py google 1200 900 2` põem o texto. A escala 2 é a de WhatsApp; para o Metricool, reduzir à metade.

O texto fica em `arte/feed.html`, `arte/story.html` e `arte/google.html`. O produtor já vai recortado e com a roupa trocada (`homem_cor.webp`, `homem_alfa.webp` e `homem_chapeu.webp`); `recorte.py` (BiRefNet, do projeto rembg) e `homem.py` mostram como foi feito. Precisa de opencv, numpy, scipy, Pillow, fonttools e playwright, com o Chrome instalado.

Fotos: Pexels 13463293 (produtor), 39146044 (chapéu), 13463274 e 13463300 (céu); Unsplash 1779043152010 (soja em linhas) e 1562702076 (folhas da frente). Já usadas: não repetir. As outras datas especiais do ano estão em `../datas_2027/`.
