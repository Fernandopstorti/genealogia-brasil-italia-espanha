"""Lista quem, na linha direta, está sem pai ou sem mãe num arquivo GEDCOM.

Uso: python ferramentas/pontas.py arvore.ged --listar Rita
     python ferramentas/pontas.py arvore.ged --raiz I1

Pessoas sem óbito e nascidas há menos de 110 anos aparecem sem datas.
"""
import argparse
import re
import sys
from datetime import date

import _comum  # noqa: F401  (ajusta a saída em UTF-8)


def ler_texto(caminho):
    with open(caminho, "rb") as arquivo:
        dados = arquivo.read()
    if dados[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return dados.decode("utf-16")
    try:
        return dados.decode("utf-8-sig")
    except UnicodeDecodeError:
        return dados.decode("latin-1")


def ler_gedcom(texto):
    pessoas, familias = {}, {}
    atual = evento = None
    for bruta in texto.splitlines():
        m = re.match(r"\s*(\d+)\s+(?:(@[^@]+@)\s+)?(\S+)\s?(.*)$", bruta)
        if not m:
            continue
        nivel, ident, tag, valor = int(m[1]), m[2], m[3].upper(), m[4].strip()
        if nivel == 0:
            atual = evento = None
            chave = (ident or "").strip("@")
            if tag == "INDI":
                atual = pessoas[chave] = {"nome": "?", "famc": [], "BIRT": {}, "DEAT": None}
            elif tag == "FAM":
                atual = familias[chave] = {"HUSB": None, "WIFE": None}
        elif atual is None:
            continue
        elif nivel == 1:
            evento = None
            if tag == "NAME" and "nome" in atual and atual["nome"] == "?":
                atual["nome"] = " ".join(valor.replace("/", " ").split()) or "?"
            elif tag == "FAMC" and "famc" in atual:
                atual["famc"].append(valor.strip("@"))
            elif tag in ("HUSB", "WIFE") and "HUSB" in atual:
                atual[tag] = valor.strip("@")
            elif tag in ("BIRT", "DEAT") and "BIRT" in atual:
                evento = atual[tag] = atual[tag] or {}
        elif nivel == 2 and evento is not None and tag in ("DATE", "PLAC"):
            evento.setdefault(tag, valor)
    return pessoas, familias


def ano(evento):
    m = re.search(r"\b(1[0-9]{3}|20[0-9]{2})\b", (evento or {}).get("DATE", ""))
    return int(m[1]) if m else None


def viva(p, numero, hoje=None):
    if p["DEAT"] is not None:
        return False
    nasceu = ano(p["BIRT"])
    if nasceu is None:
        return numero < 8  # sem datas: você, pais e avós contam como vivos
    return (hoje or date.today().year) - nasceu < 110


def linha_direta(pessoas, familias, raiz):
    """Devolve {número: id}. Pai = 2n, mãe = 2n+1."""
    numeros, fila = {}, [(1, raiz, frozenset())]
    while fila:
        n, ident, caminho = fila.pop(0)
        if ident not in pessoas or ident in caminho:
            continue
        numeros[n] = ident
        famc = pessoas[ident]["famc"]
        fam = familias.get(famc[0], {}) if famc else {}
        for papel, k in (("HUSB", 2 * n), ("WIFE", 2 * n + 1)):
            if fam.get(papel):
                fila.append((k, fam[papel], caminho | {ident}))
    return numeros


def pontas(numeros):
    saida = []
    for n in sorted(numeros):
        falta = [r for r, k in (("pai", 2 * n), ("mãe", 2 * n + 1)) if k not in numeros]
        if falta:
            saida.append((n, " e ".join(falta)))
    return saida


def main():
    p = argparse.ArgumentParser(description="Lista as pontas da linha direta")
    p.add_argument("arquivo")
    p.add_argument("--raiz", help="código da pessoa no arquivo, como I1")
    p.add_argument("--listar", metavar="NOME", help="procura o código de alguém pelo nome")
    a = p.parse_args()
    pessoas, familias = ler_gedcom(ler_texto(a.arquivo))
    if a.listar or not a.raiz:
        alvo = _comum.sem_acento(a.listar or "").lower()
        achados = [(i, q) for i, q in pessoas.items() if alvo in _comum.sem_acento(q["nome"]).lower()]
        for ident, q in achados[:40]:
            print(f"{ident}\t{q['nome']}")
        print(f"{len(achados)} pessoa(s). Escolha uma e rode com --raiz CODIGO")
        return
    raiz = a.raiz.strip("@")
    if raiz not in pessoas:
        sys.exit(f"Não achei {raiz} no arquivo. Use --listar NOME para ver os códigos.")
    numeros = linha_direta(pessoas, familias, raiz)
    lista = pontas(numeros)
    print("| Nº | Pessoa | Nascimento | Falta |\n|---|---|---|---|")
    for n, falta in lista:
        q = pessoas[numeros[n]]
        if viva(q, n):
            nasc = "(pode estar viva)"
        else:
            nasc = ", ".join(x for x in (q["BIRT"].get("DATE"), q["BIRT"].get("PLAC")) if x)
        print(f"| {n} | {q['nome']} | {nasc} | {falta} |")
    print(f"\n{len(numeros)} pessoas na linha direta, {len(lista)} pontas.")


if __name__ == "__main__":
    main()
