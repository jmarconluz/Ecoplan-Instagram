# -*- coding: utf-8 -*-
# Textos alternativos das artes do padrão 2027 e atualização dos legenda.md. Uso: python3 textos.py [MM ...]
import sys,re
from pathlib import Path
AQUI=Path(__file__).resolve().parent; sys.path.insert(0,str(AQUI)); R=AQUI.parents[1]
from pauta import POSTS
def mai(t): return t[0].upper()+t[1:]
def pt(t): t=t.strip(); return t if t[-1:] in ".?!" else t+"."
def chave(p): return p["k"] if isinstance(p["k"],str) else " ".join(p["k"])
def capa(p,tx,ap=""): return f'{mai(p["alt"])}. Na cena, em letras grandes: {chave(p)+" "+pt(tx) if tx[:1].islower() else pt(chave(p))+" "+pt(tx)}'+(f" {pt(ap)}" if ap else "")+" Ecoplan."
def cont(p): return p["t"][:1].islower() and not p["st"][:1].islower() and not p.get("hom")
def slide(s):
    if s["t"] in "LP": r=f'{pt(s["titulo"])} '+"; ".join((f"{j}, {v[0].lower()+v[1:]}" if s["t"]=="P" else v) for j,v in enumerate(s["itens"],1))+"."
    elif s["t"]=="C": r=f'{pt(s["titulo"])} '+"; ".join(f"{a}: {b[0].lower()+b[1:]}" for a,b in s["cards"])+"."
    elif s["t"]=="T": r=f'{pt(s["titulo"])} '+"; ".join(f"{a}: {b}" for a,b in s["itens"])+f'. {pt(s["nota"])}'
    elif s["t"]=="O": r=f'{s["nome"]}. {pt(s["sub"])} '+"; ".join(s["itens"])+"."
    elif s["t"]=="N": r=f'{s["num"]} {pt(s["texto"])}'
    elif s["t"]=="I": r=f'{pt(s["titulo"])} {pt(s["texto"])}'
    else: r=pt(s["texto"])
    f=s.get("fonte") or ""; return r+(f' {f if f.startswith(("Fonte","Exemplo","Números")) else "Fonte: "+f}' if f and s["t"]!="F" else (f' Fonte: {f}' if f else ""))
def alts(p):
    o={}
    if p["tipo"]=="C":
        n=len(p["slides"])+2
        if p["slides"]:
            o["slide-1"]=capa(p,p["t"],p["a"])
            for i,s in enumerate(p["slides"],2): o[f"slide-{i}"]=slide(s)
            o[f"slide-{n}"]=f'{pt(p["fim"])} '+("Telefone (77) 3611-2464. WhatsApp (77) 99971-4185." if p.get("tel") else "Envie o KML em ecoplanambiental.com.br/#enviar-kml." if p.get("serv")=="kmz" else "Fale com a Ecoplan pelo direct ou pelo link do perfil.")
        else: o["capa"]=capa(p,p["t"],p["a"])
    elif p["tipo"]=="U": o["arte"]=capa(p,p["t"],p["a"] or "; ".join(p.get("lista",[])))
    elif p["tipo"]=="R":
        o["capa"]=capa(p,p["t"],p["a"])
        if p.get("pb",True): o["plano-b_arte"]=capa(p,p["t"],p["a"] or ("" if p.get("serv")=="kmz" else p["st"]))
    if p.get("st"): o["story"]=capa(p,p["t"],p.get("st2") or p["st"]) if cont(p) else capa(p,p["st"])
    if p["tipo"]!="S": o["google"]=capa(p,p["t"],p["a"])
    N=p.get("nomes",{}); so=p.get("so"); return {N.get(k,k):re.sub(r"\s+"," ",v).replace("..",".") for k,v in o.items() if not so or k in so}
def ref(p):
    f=p["f"]; return "ver ferramentas/nivel_campanha/fotos.json" if f.startswith("local") else ("Unsplash "+f[2:] if f.startswith("u:") else "Pexels "+f)
EST="Estilo: padrão 2027, nível de campanha (gerador em ferramentas/campanha_2027)"
if __name__=="__main__":
    sel=sys.argv[1:]; n=0
    for p in POSTS:
        if sel and not any(p["data"][5:].startswith(s) for s in sel): continue
        f=R/p["dir"]/"legenda.md"; t=f.read_text(encoding="utf-8") if f.exists() else ""; A="\n".join(f"- {k}: {v}" for k,v in alts(p).items())
        if p["data"][5:7]>"02":
            t=re.sub(r"^Estilo:.*$",EST,t,flags=re.M); t=re.sub(r"^Arte:.*$",f"Arte: foto {ref(p)} (licença livre, sem crédito obrigatório)",t,flags=re.M)
            i=t.index("TEXTO ALTERNATIVO"); t=t[:i]+"TEXTO ALTERNATIVO\n\n"+A+"\n"
        else:
            m="## ARTES NO PADRÃO 2027 (30/12/2026)"; i=t.find(m); t=t[:i] if i>=0 else t
            t=t.replace("aguardando o sim do dono da conta","aprovada pelo dono da conta em 30/12/2026")
            t=t.rstrip()+f"\n\n{m}\n\nPedido do dono da conta em 30/12/2026: \"Vamos estabelecer um novo padrão de posts no Instagram [...] um novo padrão para 2027. Refaça as artes que tinha feito\". Estas imagens substituem as anteriores no Metricool; as anteriores ficam na pasta como reserva. Fatos, fontes e legenda não mudaram. Gerador: ferramentas/campanha_2027. Foto: {ref(p)} (licença livre, sem crédito obrigatório).\n\nTexto alternativo:\n\n{A}\n"
        f.parent.mkdir(parents=True,exist_ok=True); f.write_text(t,encoding="utf-8"); n+=1
    print("legendas atualizadas:",n)
