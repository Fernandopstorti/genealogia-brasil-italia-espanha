"""Cria a pasta minha-familia/ com os modelos. Não sobrescreve nada.

Uso: python ferramentas/iniciar.py
"""
import shutil

from _comum import FAMILIA, RAIZ

COPIAR = ["DOSSIE.md", "LIVROS.md", "PROPOSTAS.md", "ALTERACOES.md", "restritas.csv"]


def iniciar(destino=FAMILIA):
    criados = []
    for pasta in ("fichas", "documentos", "diario"):
        (destino / pasta).mkdir(parents=True, exist_ok=True)
    for nome in COPIAR:
        alvo = destino / nome
        if not alvo.exists():
            shutil.copyfile(RAIZ / "modelos" / nome, alvo)
            criados.append(nome)
    return criados


if __name__ == "__main__":
    novos = iniciar()
    print("Pasta pronta:", FAMILIA)
    print("Criados:", ", ".join(novos) if novos else "nada, já existia tudo")
