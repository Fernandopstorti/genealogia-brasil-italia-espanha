---
name: pesquisar-pessoa
description: Procura os pais de um antepassado percorrendo todas as fontes do lugar e da época, no Brasil, na Itália ou na Espanha. Use em "quem são os pais de", "acha a origem de", "travei em", "continua" ou "próxima pessoa".
---

# Pesquisar uma pessoa

## 1. Prepare

1. Leia `metodos/02-prova.md`, `metodos/07-ritmo-e-bloqueios.md`, `fontes/gerais.md` e o guia **só** do país do ramo.
2. Leia a ficha. Não existe? `python ferramentas/nova_ficha.py "NOME" --numero N --pais italia|espanha|brasil`. Se não grava arquivos, mantenha a mesma lista na conversa.
3. Falta época ou lugar? Estime uma faixa e diga que é estimativa. Falta o município na Europa? O alvo agora é descobri-lo, nos documentos do Brasil.
4. Diga em três linhas: quem é, qual vaga procura e por onde começa.

## 2. Busque

Nesta ordem, sem pular:

1. fontes que a pessoa já tem: abra as imagens;
2. fichas repetidas na árvore e dicas;
3. registros indexados, com variantes (`python ferramentas/variantes.py SOBRENOME`);
4. texto completo, por pares de nomes, com teste de controle;
5. **filhos e irmãos** (`metodos/03-buscar-pelos-filhos.md`);
6. fontes do país, conforme a época;
7. livros folheados;
8. árvores de terceiros, livros e jornais.

A cada fonte, anote na hora: situação, data, grafias, período, lugar e resultado. Pista boa é para seguir até confirmar, descartar ou esgotar.

Não navega? Entregue as buscas prontas, em grupos de até três, e espere os resultados.

## 3. Achou um candidato

Siga o roteiro `conferir` antes de dizer que achou. Confirmado? Os pais viram as próximas vagas.

## 4. Antes de encerrar

- Nenhuma linha ficou `A TESTAR` por palpite. `N/A` tem motivo objetivo.
- Bloqueio está como `BLOQUEADO`, não como negativo.
- Ficha, diário e próximo passo atualizados. Rode `python ferramentas/painel.py`.

Conte: pais achados, com grau e fonte; depois **todas** as fontes com o resultado de cada uma; por fim, o próximo passo. Esgotou a internet? Diga exatamente que livro falta, onde está e com que nomes e anos procurar.
