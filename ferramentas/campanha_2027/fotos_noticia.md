# Fotos para as notícias das 18:00

Fotos inéditas do Pexels (licença livre, sem crédito obrigatório), já testadas no gerador do padrão 2027 e comparadas com as artes de 2026 em 31/12/2026. São para as notícias; os posts de serviço usam outras.

Como usar:

1. Escolha pelo assunto e copie o número, o encaixe (`m`) e o que a foto mostra (`alt`) para o `peca.json`. A foto não pode contradizer a notícia.
2. Cada foto serve uma vez só. Antes, veja se o número não está em `fotos_usadas_noticia.json` nem no nome de um arquivo `noticia_..._foto-<número>_...` do Google Drive.
3. Depois de usar, o registro fica no nome do arquivo no Drive. A programação semanal passa os números para `fotos_usadas_noticia.json` e tira a linha desta tabela.
4. Quando sobrarem menos de 10 fotos, a programação semanal procura outras com `procura_foto.py perto <números daqui>` (o mesmo ensaio tem números vizinhos), testa e acrescenta.

| Assunto | Foto (`f`) | Encaixe (`m`) | O que mostra (`alt`) | Observação |
|---|---|---|---|---|
| Chuva e tempo | 38328340 | ceu | lavoura verde sob céu carregado de nuvens |  |
| Chuva e tempo | 38328339 | ceu | lavoura de milho novo sob nuvens carregadas |  |
| Chuva e tempo | 9388194 | ceu | fim de tarde com nuvens escuras sobre o campo |  |
| Alerta e aviso | 19299963 | ceu | céu alaranjado com uma nuvem, ao entardecer |  |
| Seca e estiagem | 30509166 | dentro | campos secos e dourados, com árvores no meio | `"ky": 0.17`, para a árvore não cobrir a letra do meio |
| Soja | 38328333 | ceu | lavoura de soja verde até o horizonte |  |
| Soja | 38422715 | ceu | lavoura de soja nova em linhas |  |
| Soja | 38422720 | dentro | entrelinha de soja vista de perto, com palhada no chão |  |
| Soja | 38422722 | dentro | linhas de soja vistas de perto |  |
| Soja e safra | 38328335 | chao | linhas de soja em curva, vistas de cima |  |
| Milho | 38328328 | ceu | milho verde sob céu carregado |  |
| Milho | 38422716 | ceu | milho verde sob céu azul |  |
| Milho | 38422709 | ceu | lavoura de milho até o horizonte |  |
| Milho e safrinha | 33786748 | ceu | milho novo sob céu claro |  |
| Algodão | 40650619 | dentro | capulhos de algodão vistos de perto |  |
| Algodão | 13924889 | dentro | algodão aberto na linha da colhedora | palavra curta (até 5 letras), para a máquina não cobrir o começo |
| Sorgo | 40650624 | dentro | panículas de sorgo vermelho |  |
| Colheita e safra | 31226927 | ceu | colheitadeira em lavoura de soja madura | a marca da máquina já é apagada pelo gerador |
| Colheita e safra | 9388170 | ceu | campo colhido, com mata ao fundo |  |
| Solo e preparo | 40650620 | ceu | terra preparada para o plantio |  |
| Irrigação e água | 40650623 | ceu | pivô central sobre lavoura verde |  |
| Pecuária | 4783422 | ceu | pasto no fim da tarde, com gado ao longe |  |
| Pecuária | 9388195 | ceu | gado em um morro verde, ao entardecer |  |
| Pecuária | 12635786 | dentro | gado na sombra das árvores | palavra curta (até 5 letras) |
| Drone e tecnologia | 11620149 | ceu | drone voando sobre lavouras |  |
| Crédito e mercado | 11620157 | ceu | lavouras ao pôr do sol, vistas do alto |  |
| Lei, CAR e vegetação nativa | 12340775 | chao | talhões com faixa de mata, vistos de cima |  |
| Unidade de conservação | 17685265 | dentro | paredões de pedra cercados de vegetação baixa, vistos do alto |  |
| Energia | 12340772 | chao | torre de energia entre lavouras, vista de cima |  |
| Frete e escoamento | 40650614 | dentro | trilhos de trem cobertos de folhas secas, com a locomotiva ao fundo | palavra curta; conferir se o trilho não cobre o pé de um E |
| Prazo e norma | 4783415 | ceu | árvore no meio do campo dourado |  |
| Prazo e norma | 4783424 | ceu | capim dourado com o sol baixo |  |
