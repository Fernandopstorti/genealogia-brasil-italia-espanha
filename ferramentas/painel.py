"""Monta minha-familia/PAINEL.md a partir das fichas.

Uso: python ferramentas/painel.py
"""
import re

from _comum import FAMILIA


def campo(texto, nome):
    m = re.search(rf"^\*\*{re.escape(nome)}:\*\*[ \t]*(.*)$", texto, re.M)
    return m.group(1).strip().replace("|", "/") if m else ""


def montar(pasta):
    linhas, abertas = [], []
    for arquivo in sorted(pasta.glob("*.md")):
        texto = arquivo.read_text(encoding="utf-8")
        titulo = re.search(r"^# (.+)$", texto, re.M)
        titulo = titulo.group(1).strip() if titulo else arquivo.stem
        status = campo(texto, "Status") or "?"
        testar = len(re.findall(r"^\|.*\|\s*A TESTAR\s*\|", texto, re.M))
        bloqueadas = len(re.findall(r"^\|.*\|\s*BLOQUEADO\b", texto, re.M))
        linhas.append(
            f"| [{titulo}](fichas/{arquivo.name}) | {status} | {campo(texto, 'Falta')} "
            f"| {testar} | {bloqueadas} | {campo(texto, 'Próximo passo')} |"
        )
        if status.upper().startswith(("ABERTA", "EM ANDAMENTO")):
            abertas.append(titulo)
    proxima = abertas[0] if abertas else "nenhuma"
    return "\n".join(
        [
            "# Painel",
            "",
            "Gerado por `ferramentas/painel.py`. Não edite à mão.",
            "",
            f"**Próxima da fila:** {proxima}",
            "",
            "| Pessoa | Situação | Falta | A testar | Bloqueadas | Próximo passo |",
            "|---|---|---|---|---|---|",
            *linhas,
            "",
        ]
    )


if __name__ == "__main__":
    pasta = FAMILIA / "fichas"
    if not pasta.is_dir():
        raise SystemExit("Ainda não há fichas. Rode antes: python ferramentas/iniciar.py")
    (FAMILIA / "PAINEL.md").write_text(montar(pasta), encoding="utf-8")
    print("Painel atualizado:", FAMILIA / "PAINEL.md")
