# -*- coding: utf-8 -*-
# Peça avulsa no padrão 2027 (notícia das 18:00, data especial, aviso): a partir de um JSON, sem mexer na pauta.
# Uso: python3 avulsa.py peca.json pasta_de_saida [arte,story,google]
# Exemplo de peca.json (os textos entre <> são para trocar):
# {"k":"CHUVA","t":"<título, até 2 linhas>","a":"<apoio, até 2 linhas>","f":"<número da foto no Pexels>","m":"ceu",
#  "alt":"<o que a foto mostra>","st":"<frase do Story; vazio = sem Story>","fonte":"<órgão e data>","q":{"fx":0.5}}
# k = palavra ou número da cena (até 9 letras; duas linhas = lista ["LINHA 1","LINHA 2"]). m = ceu | dentro | chao. Demais ajustes: README.md.
import sys,os,json
from pathlib import Path
if len(sys.argv)<3: sys.exit(__doc__ or "Uso: python3 avulsa.py peca.json pasta_de_saida [arte,story,google]")
p=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); os.environ["SAIDA"]=str(Path(sys.argv[2]).resolve())
sys.path.insert(0,str(Path(__file__).resolve().parent))
import gerar,textos
d=dict(tipo="U",data="2027-00-00",dir=".",serv="",a="",st="",slides=[],fonte=None,fim=""); d.update(p)
for c in ("k","t","f","m","alt"):
    if not d.get(c): sys.exit(f"Falta o campo {c} em {sys.argv[1]}")
if any("[" in str(d.get(c) or "") or "<" in str(d.get(c) or "") for c in ("t","a","st","fonte")): sys.exit("Há texto por preencher entre colchetes ou sinais <>. Complete antes de gerar.")
av=gerar.roda([d],[s for s in (sys.argv[3].split(",") if len(sys.argv)>3 else []) if s])
Path(sys.argv[2]).mkdir(parents=True,exist_ok=True); (Path(sys.argv[2])/"texto_alternativo.json").write_text(json.dumps(textos.alts(d),ensure_ascii=False,indent=1),encoding="utf-8")
print("texto alternativo em texto_alternativo.json"); sys.exit(1 if any("ERRO" in str(a) for a in av) else 0)
