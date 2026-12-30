"""Sugere grafias de um sobrenome italiano, espanhol ou português.

Uso: python ferramentas/variantes.py Fontebella [--max 30]

São sugestões para buscar, não prova de que é a mesma família.
"""
import argparse
import re

from _comum import sem_acento

TROCAS = [
    (r"([bcdfglmnprstvz])\1", r"\1"),
    (r"(?<=[aeiou])([ltnsrcz])(?=[aeiou])", r"\1\1"),
    (r"cch", "ch"), (r"cch", "qu"), (r"ch(?=[ei])", "qu"), (r"qu(?=[ei])", "ch"),
    (r"^gia", "ja"), (r"^gio", "jo"), (r"^giu", "ju"), (r"^j", "gi"), (r"^z", "s"),
    (r"gn", "nh"), (r"gn", "n"), (r"nh", "gn"),
    (r"gli", "lh"), (r"lh", "gli"), (r"ll", "lh"),
    (r"^v", "b"), (r"^b", "v"), (r"^s(?=[cpt])", "es"), (r"^es(?=[cpt])", "s"),
    (r"^h", ""), (r"^(?=[aeiou])", "h"), (r"ez$", "es"), (r"es$", "ez"),
    (r"z", "s"), (r"x", "s"), (r"ss", "c"), (r"[aeio]$", ""),
    (r"i$", "e"), (r"i$", "o"), (r"o$", "i"), (r"e$", "i"), (r"a$", "o"), (r"o$", "a"),
]
PREFIXOS = r"^(de|di|da|dal|dalla|del|della|do|dos)\s+"


def variantes(sobrenome, maximo=30):
    base = " ".join(sem_acento(sobrenome).lower().split())
    inicio = [base]
    if re.match(PREFIXOS, base):
        inicio += [base.replace(" ", ""), re.sub(PREFIXOS, "", base)]
    vistas, camada = list(inicio), inicio
    for _ in range(2):
        nova = []
        for nome in camada:
            for padrao, troca in TROCAS:
                v = re.sub(padrao, troca, nome, count=1)
                if len(v) >= 3 and v not in vistas:
                    vistas.append(v)
                    nova.append(v)
        camada = nova
    return [v.title() for v in vistas[1 : maximo + 1]]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Sugere grafias de um sobrenome")
    p.add_argument("sobrenome")
    p.add_argument("--max", type=int, default=30)
    a = p.parse_args()
    print("\n".join(variantes(a.sobrenome, a.max)))
