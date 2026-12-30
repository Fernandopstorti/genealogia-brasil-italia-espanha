"""Funções usadas pelas outras ferramentas. Só biblioteca padrão."""
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FAMILIA = RAIZ / "minha-familia"

for _saida in (sys.stdout, sys.stderr):
    if hasattr(_saida, "reconfigure"):
        _saida.reconfigure(encoding="utf-8", errors="replace")


def sem_acento(texto):
    base = unicodedata.normalize("NFD", texto)
    return "".join(c for c in base if unicodedata.category(c) != "Mn")


def nome_de_arquivo(texto):
    limpo = re.sub(r"[^\w\s-]", "", sem_acento(texto)).strip()
    return re.sub(r"\s+", "-", limpo) or "sem-nome"


def fontes_do_guia(arquivo):
    """Lê as linhas '| I2 | Nome da fonte | ...' de um guia em fontes/."""
    achadas = []
    for linha in Path(arquivo).read_text(encoding="utf-8").splitlines():
        partes = [p.strip() for p in linha.strip().strip("|").split("|")]
        if len(partes) >= 3 and re.fullmatch(r"[GBIE]\d+", partes[0]):
            achadas.append((partes[0], partes[1]))
    return achadas
