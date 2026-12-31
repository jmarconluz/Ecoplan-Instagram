# -*- coding: utf-8 -*-
# Gera o legenda.md de cada pasta
import sys,os,re,glob
import json
from pathlib import Path
AQUI=Path(__file__).resolve().parent; sys.path.insert(0,str(AQUI))
from base import P,S,dia
import c1,c2,c3
FT=json.load(open(AQUI/'fotos.json',encoding='utf-8'))
CRE="Consultoria imobiliária: CRECI-BA nº 35545 – Juliano Marcon da Luz."
TEL="Fale com a Ecoplan:\nTelefone (77) 3611-2464\nWhatsApp (77) 99971-4185"
def goo(t):
    # o Google lê como telefone 8 ou mais dígitos juntos, mesmo com ponto ou barra: "Lei 12.651/2012" vira "Lei 12.651, de 2012"
    t=t.replace("(UE) 2023/1115","da União Europeia 1115, de 2023")
    return re.sub(r"(\d{1,2}\.\d{3})/(\d{4})",r"\1, de \2",t)
def fonte_foto(n): f=FT[f"{n:02d}"]; return f'{f["banco"]} {f["id"]}'
def fim(p,g=False):
    o=[]
    if p.get("q") and not g: o.append(f'{p["q"]} Conte nos comentários.')
    elif not p.get("hom") and not g: o.append("Envie este vídeo para quem precisa." if p["tipo"]=="R" else "Envie este post para quem precisa.")
    if p["serv"]=="kmz": o.append("Acesse a ferramenta direto no site:\n"+("https://www." if g else "")+"ecoplanambiental.com.br/#enviar-kml")
    if g: o.append("" if p.get("hom") else "Fale com a Ecoplan pelos contatos deste perfil.")
    elif p.get("tel"): o.append(TEL)
    elif not p.get("hom"): o.append("Fale com a Ecoplan pelo direct ou pelo link do perfil.")
    if p["serv"]=="imob": o.append(CRE)
    if p.get("fonte"): o.append("Fonte: "+p["fonte"].rstrip(".")+".")
    return "\n\n".join(x for x in o if x)
def alt(p,n,s=None):
    f=" sobre foto" if p.get("foto") is not None and n in("slide-1","arte","capa") else ""
    if s is None: return f'Arte da Ecoplan{f} com o título "{(p["num"]+" "+p["rot"]) if p.get("num") else p["titulo"]}".'
    if s["t"] in "LP": return f'{s["titulo"]}: '+"; ".join(s["itens"])+"."
    if s["t"]=="C": return f'{s["titulo"]}: '+"; ".join(f"{a}: {b}" for a,b in s["cards"])+"."
    if s["t"]=="F": return s["texto"]
    if s["t"]=="N": return f'{s["num"]}: {s["texto"]}. {s["fonte"]}'
    return f'Desenho. {s["titulo"]}: {s["texto"]}'
SOVIDEO=("06-04","06-10","11-25")
def pend(p): return any(k in (p.get("conf") or "")+p["leg"]+p.get("apoio","") for k in ("CONFIRMAR","PREENCHER"))
def situacao(p):
    if p["tipo"]=="R": return "Capa e roteiro prontos em 30/12/2026. FALTA GRAVAR O VÍDEO"+(": não agendar sem ele." if p["data"][5:] in SOVIDEO else ". Sem o vídeo, sai como imagem única (plano B, no fim desta página).")+(" FALTA CONFIRMAR A DATA (ver Conferir antes)." if pend(p) else "")
    return ("Arte pronta em 30/12/2026. FALTA CONFIRMAR (ver Conferir antes): não agendar com texto entre colchetes." if pend(p) else "Arte pronta em 30/12/2026, sem agendamento.")
def md(p):
    d,m=p["data"][8:],p["data"][5:7]; h=p.get("hora","10:00").zfill(5); n=len(p["slides"])+2
    fm={"R":"Reel (capa pronta) + Story + Google","C":f"Carrossel de {n} imagens + Story + Google" if p["slides"] else "Carrossel (só a capa) + Story + Google","U":"Imagem única + Story + Google"}[p["tipo"]]
    tp="data especial ou comunicado" if p.get("hom") else "serviço"
    o=[f"Situação: {situacao(p)}",f"Tipo: {tp}",f'Serviço: {S[p["serv"]]}',f"Formato: {fm}",f'Publicação prevista: {d}/{m}/2027 ({dia(p["data"])}), feed às {h}, Story às 12:00, Google às {h}; notícia às 18:00 em aberto',
       "Marcar como feito com IA: não","Estilo: Essencial (gerador em ferramentas/essencial_2027)"]
    o.append("Arte: "+(f'foto {fonte_foto(p["foto"])} (licença livre, sem crédito obrigatório)' if p.get("foto") is not None else "ilustração própria"))
    if p.get("conf"): o.append("Conferir antes: "+p["conf"])
    o+=["","LEGENDA","",p["leg"],"",fim(p),"","STORY (sem texto de legenda)",p["st"],"","GOOGLE (PERFIL DA EMPRESA)",""]+([] if p["leg"].split()[:3]==p["titulo"].split()[:3] else [p["titulo"]+("" if p["titulo"].endswith("?") else "."),""])+[goo(p["leg"]),"",goo(fim(p,True))]
    if p["tipo"]=="R": o+=["","ROTEIRO DO VÍDEO (fala de 15 a 25 segundos)","",f'Na tela, desde o primeiro segundo: "{p["titulo"]}"',f'Fala: {p["leg"]}',f'O que filmar: {p["grav"]}','Fim: logo da Ecoplan e "Fale com a gente pelo direct".']
    if p["tipo"]=="R": o+=["","SE O VÍDEO NÃO FOR GRAVADO",""]+(["Sem plano B: o assunto só funciona em vídeo. Avisar o dono da conta com uma semana de antecedência."] if p["data"][5:] in SOVIDEO else ['Publicar como imagem única: plano-b_arte.jpg no feed e plano-b_story.jpg no Story. O Google fica igual.']+([] if p.get("hom") or p.get("q") else ['Na legenda, trocar "Envie este vídeo para quem precisa." por "Envie este post para quem precisa."']))
    o+=["","TEXTO ALTERNATIVO",""]
    if p["tipo"]=="C" and p["slides"]:
        o.append(f'- slide-1: {alt(p,"slide-1")}'); o+=[f"- slide-{i}: {alt(p,'',s)}" for i,s in enumerate(p["slides"],2)]; o.append(f"- slide-{n}: Fechamento da Ecoplan, com o convite para falar pelo direct.")
    else: o.append(f'- {"arte" if p["tipo"]=="U" else "capa"}: {alt(p,"arte")}')
    if p["tipo"]=="R" and p["data"][5:] not in SOVIDEO: o.append(f'- plano-b_arte: {alt(p,"arte")}')
    o.append(f'- story: "{p["st"]}"'); o.append(f'- google: Arte da Ecoplan com o título "{p["titulo"]}".'); return re.sub(r"\n{3,}","\n\n","\n".join(o))+"\n"
if __name__=="__main__":
    R=sys.argv[1] if len(sys.argv)>1 else str(AQUI.parents[1]); mx=[]
    for p in P:
        os.makedirs(f'{R}/{p["dir"]}',exist_ok=True); open(f'{R}/{p["dir"]}/legenda.md',"w",encoding="utf-8").write(md(p))
        c=len(p["leg"]+"\n\n"+fim(p)); mx.append((c,p["data"][5:]))
    print("maiores legendas:",sorted(mx)[-6:],"| acima de 650:",sum(c>650 for c,_ in mx),"| pendentes de confirmação:",[p["data"][5:] for p in P if pend(p)])
