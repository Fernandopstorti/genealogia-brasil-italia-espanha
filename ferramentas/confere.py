"""Confere o repositório antes de publicar.

Uso: python ferramentas/confere.py                 (só confere)
     python ferramentas/confere.py --sincronizar   (copia .claude/skills para .agents/skills)

Procura dado pessoal evidente, link quebrado e roteiros diferentes.
NÃO reconhece nomes de família: isso alguém precisa ler.
"""
import re
import shutil
import sys

from _comum import RAIZ

FORA = {".git", "minha-familia", "__pycache__", "node_modules"}
TEXTO = {".md", ".py", ".js", ".yml", ".csv", ".ged", ".json", ".txt"}
SUSPEITOS = {
    "e-mail": r"[\w.+-]+@[\w-]+\.[a-z]{2,}(?:\.[a-z]{2,})?",
    "ficha do FamilySearch": r"\b(?=[A-Z0-9]*\d)[A-Z0-9]{4}-(?=[A-Z0-9]*[A-Z])[A-Z0-9]{3,4}\b",
    "registro do FamilySearch": r"\b[13]:[12]:[A-Z0-9]{4}-",
    "ato do Antenati": r"an_u[ad]\d{4,}",
    "CPF": r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b",
    "telefone": r"\+\d{2}[ \d()-]{8,}\d",
    "pasta do computador": r"[A-Za-z]:\\\\?(?:Users|Dev)|/(?:Users|home)/\w+",
    "letra invisível": "[\u200b\u200e\u200f\u202a-\u202e\u2060\ufeff]",
}


def arquivos(raiz=RAIZ):
    for a in sorted(raiz.rglob("*")):
        if a.is_file() and not FORA & set(a.relative_to(raiz).parts):
            yield a


def ancoras(texto):
    achadas = set()
    for titulo in re.findall(r"^#{1,6}\s+(.+)$", texto, re.M):
        limpo = re.sub(r"[^\w\s-]", "", titulo.strip().lower())
        achadas.add(limpo.replace(" ", "-"))
    return achadas


def dados_pessoais(raiz=RAIZ):
    erros = []
    for a in arquivos(raiz):
        if a.suffix not in TEXTO or a.name == "confere.py":
            continue
        for n, linha in enumerate(a.read_text(encoding="utf-8").splitlines(), 1):
            for nome, padrao in SUSPEITOS.items():
                if re.search(padrao, linha):
                    erros.append(f"{a.relative_to(raiz)}:{n}: parece {nome}")
    return erros


def links_quebrados(raiz=RAIZ):
    erros = []
    for a in arquivos(raiz):
        if a.suffix != ".md":
            continue
        texto = re.sub(r"```.*?```", "", a.read_text(encoding="utf-8"), flags=re.S)
        for alvo in re.findall(r"\]\(([^)\s]+)\)", texto):
            if re.match(r"[a-z]+:", alvo):
                continue
            caminho, _, ancora = alvo.partition("#")
            destino = (a.parent / caminho).resolve() if caminho else a
            if not destino.exists():
                erros.append(f"{a.relative_to(raiz)}: link quebrado {alvo}")
            elif ancora and ancora not in ancoras(destino.read_text(encoding="utf-8")):
                erros.append(f"{a.relative_to(raiz)}: título não existe {alvo}")
    return erros


def roteiros(raiz=RAIZ):
    um, dois = raiz / ".claude" / "skills", raiz / ".agents" / "skills"

    def conteudo(base):
        return {
            str(a.relative_to(base)): a.read_text(encoding="utf-8")
            for a in base.rglob("*") if a.is_file()
        }

    a, b = conteudo(um), conteudo(dois)
    erros = [f"roteiro diferente ou faltando: {n}" for n in sorted(set(a) | set(b)) if a.get(n) != b.get(n)]
    for nome, texto in a.items():
        pasta = nome.replace("\\", "/").split("/")[0]
        if not re.match(rf"---\nname: {re.escape(pasta)}\ndescription: .+\n---\n", texto):
            erros.append(f"cabeçalho do roteiro errado: {nome}")
    return erros


def sincronizar(raiz=RAIZ):
    destino = raiz / ".agents" / "skills"
    if destino.exists():
        shutil.rmtree(destino)
    shutil.copytree(raiz / ".claude" / "skills", destino)


def main():
    if "--sincronizar" in sys.argv:
        sincronizar()
        print("Roteiros copiados para .agents/skills")
    erros = dados_pessoais() + links_quebrados() + roteiros()
    for e in erros:
        print("ERRO", e)
    if "SEU-USUARIO" in (RAIZ / "README.md").read_text(encoding="utf-8"):
        print("AVISO troque SEU-USUARIO pelo seu usuário do GitHub no README.md e no COMANDOS.md")
    if erros:
        sys.exit(f"{len(erros)} problema(s).")
    print("Tudo certo. Falta alguém ler se não sobrou nome de família.")


if __name__ == "__main__":
    main()
