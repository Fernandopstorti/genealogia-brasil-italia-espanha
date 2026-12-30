# Por onde começar

Não tem documento nenhum? Leia antes [começar do zero](00-comecar-do-zero.md).

## Trabalhe pelas pontas

**Ponta** é o antepassado em linha direta que está sem pai ou sem mãe. A pesquisa é uma fila de pontas.

1. Liste as pontas. Com um GEDCOM: `python ferramentas/pontas.py arvore.ged --raiz I1`.
2. Comece pela **mais próxima de você**. Ela tem mais documentos, e um erro embaixo derruba tudo o que está acima.
3. Trabalhe **uma pessoa por vez**, com uma [ficha](../modelos/FICHA.md).
4. Achou pai ou mãe? Eles viram pontas novas. A fila cresce, e isso é bom sinal.

Uma ponta sai da fila de dois jeitos: **resolvida**, com prova, ou **esgotada online**, com todas as fontes possíveis testadas e escrito o que só existe em arquivo.

## Numere a linha direta

Você é o 1. O pai de qualquer pessoa *n* é **2n**, e a mãe, **2n + 1**. Seu pai é 2, sua mãe é 3, o pai da sua mãe é 6. O número diz de que lado a pessoa está e qual vaga está vazia.

## Escolha a fonte pela época e pelo lugar

O que existe depende de **quando e onde** a pessoa nasceu, casou e morreu. Veja a [tabela por época](../fontes/gerais.md#o-que-cada-um-dos-três-países-oferece-por-época).

## A ordem que gastou menos tempo

1. **O que você já tem.** Abra as imagens das fontes já anexadas à árvore. Um lugar errado ou um nome não lido costuma estar ali.
2. **Fichas repetidas** e dicas do site.
3. **Registros indexados**, com todas as grafias.
4. **Texto completo**, por pares de nomes.
5. **Documentos dos filhos e dos irmãos.**
6. **Fontes do país:** Hospedaria, Antenati, escrituras.
7. **Livro folheado**, quando você sabe lugar e época.
8. **Árvores de terceiros, livros e jornais.**

É ordem, não corte: as últimas também são feitas.

## Quando dizer que acabou

Só com a lista da ficha inteira marcada. Nós já pulamos fontes por achar que "não ia dar nada" e tivemos de voltar. O palpite sobre uma fonte costuma ser pior que cinco minutos nela.
