"""Cria a ficha de uma pessoa, com a lista de fontes do país. Nunca sobrescreve.

Uso: python ferramentas/nova_ficha.py "Pietro Fontebella" --numero 40 --pais italia
"""
import argparse
import sys
from datetime import date

from _comum import FAMILIA, RAIZ, fontes_do_guia, nome_de_arquivo

GUIAS = {
    "brasil": ["gerais", "brasil"],
    "italia": ["gerais", "brasil", "italia"],
    "espanha": ["gerais", "brasil", "espanha"],
}


def montar(nome, numero, pais, hoje=None):
    hoje = hoje or date.today().strftime("%d/%m/%Y")
    linhas = [
        f"| {codigo} | {fonte} | A TESTAR | | |"
        for guia in GUIAS[pais]
        for codigo, fonte in fontes_do_guia(RAIZ / "fontes" / f"{guia}.md")
    ]
    titulo = f"{numero}. {nome}" if numero else nome
    texto = (RAIZ / "modelos" / "FICHA.md").read_text(encoding="utf-8")
    trocas = {
        "{{TITULO}}": titulo,
        "{{DATA}}": hoje,
        "{{NUMERO}}": str(numero or ""),
        "{{FONTES}}": "\n".join(linhas),
    }
    for marca, valor in trocas.items():
        texto = texto.replace(marca, valor)
    return texto


def main():
    p = argparse.ArgumentParser(description="Cria a ficha de uma pessoa")
    p.add_argument("nome")
    p.add_argument("--numero", type=int, help="número na linha direta (pai = 2n, mãe = 2n+1)")
    p.add_argument("--pais", choices=sorted(GUIAS), default="brasil")
    a = p.parse_args()
    prefixo = f"{a.numero:05d}_" if a.numero else ""
    destino = FAMILIA / "fichas" / f"{prefixo}{nome_de_arquivo(a.nome)}.md"
    if destino.exists():
        sys.exit(f"Já existe, não mexi: {destino}")
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(montar(a.nome, a.numero, a.pais), encoding="utf-8")
    print("Ficha criada:", destino)


if __name__ == "__main__":
    main()
