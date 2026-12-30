# Ferramentas

Precisam só do [Python](https://www.python.org/downloads/) 3.9 ou mais novo. No Windows, se `python` não funcionar, use `py`. Quem usa Claude Code ou Codex não precisa rodar nada: a IA roda.

| Comando | O que faz |
|---|---|
| `python ferramentas/iniciar.py` | Cria `minha-familia/` com os modelos |
| `python ferramentas/variantes.py Fontebella` | Sugere grafias para buscar |
| `python ferramentas/pontas.py arvore.ged --listar Rita` | Acha o código de alguém no GEDCOM |
| `python ferramentas/pontas.py arvore.ged --raiz I1` | Lista quem está sem pai ou sem mãe na linha direta |
| `python ferramentas/nova_ficha.py "Nome" --numero 40 --pais italia` | Cria a ficha com a lista de fontes. País: `brasil`, `italia` ou `espanha` |
| `python ferramentas/painel.py` | Monta o painel com a fila |
| `python ferramentas/confere.py` | Confere o repositório antes de publicar |

Nenhuma delas acessa a internet nem apaga o que é seu.

## Auxiliares de navegador

`familysearch.js` e `antenati.js` são para uma IA que controla o navegador, com o acordo da pessoa. Fazem um pedido por vez, param no primeiro aviso do site e só leem. Leia antes as [notas técnicas](../metodos/10-notas-tecnicas.md) e os termos de cada site. Dependem de endereços internos, que podem mudar sem aviso.
