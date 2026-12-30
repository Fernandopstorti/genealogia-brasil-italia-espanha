# Notas técnicas para a IA

Para quem controla um navegador. Leia antes [ritmo e bloqueios](07-ritmo-e-bloqueios.md).

> **Aviso.** Os endereços abaixo são os que as próprias páginas usam. Não são API pública, não têm garantia e podem mudar. Os termos dos sites podem restringir acesso automatizado. Use só no **modo navegador**, com o acordo da pessoa, para consultas pequenas e de leitura. Não leia cookie nem token, não altere a árvore por aqui e não baixe em massa.

Conferidos em dezembro de 2026. Há dois arquivos prontos, com o ritmo embutido: `ferramentas/familysearch.js` e `ferramentas/antenati.js`.

## Navegador

- Cada agente cria a **sua aba** e a identifica em toda chamada, inclusive na captura de tela.
- A aba deve estar à frente. Em segundo plano, temporizadores congelam e imagens não aparecem.
- Chamada longa estoura o limite da ferramenta. Rode o laço em segundo plano, guarde numa variável da página e leia depois.
- Erro dentro de função assíncrona some em silêncio: guarde a mensagem.
- Navegar apaga as funções da página. Recarregue o arquivo.
- **Filtre antes de imprimir.** Uma busca crua pode devolver 30 mil caracteres: no máximo 15 linhas curtas.
- A captura pode vir atrasada. Em formulário, confira o valor do campo antes de salvar.

## FamilySearch: consultas de leitura

Numa página de `www.familysearch.org`, com a pessoa já logada, `Accept: application/json`.

| Para | Endereço |
|---|---|
| Registros | `/service/search/hr/v2/personas?q.givenName=&q.surname=&count=20` |
| Texto completo | `/service/search/fulltext/search?q.text=&count=20&offset=0&m.defaultFacets=on&m.queryRequireDefault=on` |
| Árvore | `/service/search/tree/v2/personas?q.givenName=&q.surname=&count=20` |
| Genealogias | `/service/search/lls/v2/personas?q.givenName=&q.surname=&count=20` |
| Pais, cônjuges e filhos de uma ficha | `/service/tree/tree-data/r9/family-members/person/<ID>` |
| Dicas de registro | `/service/tree/tree-data/record-matches/<ID>/all` |

**Campos da busca:** `q.fatherGivenName`, `q.fatherSurname`, `q.motherGivenName`, `q.motherSurname`, `q.spouseGivenName`, `q.spouseSurname`, `q.birthLikePlace`, `q.birthLikeDate.from`, `q.birthLikeDate.to`, e o mesmo com `marriageLike` e `deathLike`.

**Resposta:** a pessoa principal é `persons[0]`. Pais e cônjuge estão em `relationships`. Em `ParentChild`, `person1` é o genitor. No texto completo, o texto às vezes falta em `content.textDocument.text`: use o `content` inteiro.

### Filtros de lugar e data no texto completo

| Filtro | Acrescente |
|---|---|
| Espanha | `&c.recordPlace2=on&f.recordPlace1=5,Spain` |
| Andaluzia | `&c.recordPlace3=on&f.recordPlace2=5,Spain,Andalusia` |
| Itália | `&c.recordPlace2=on&f.recordPlace1=5,Italy` |
| Província italiana | `&c.recordPlace3=on&f.recordPlace3=5,Italy,Veneto,<Província>` |
| Brasil | `&c.recordPlace2=on&f.recordPlace1=8,Brazil` |
| Município brasileiro | `&c.recordPlace3=on&f.recordPlace3=8,Brazil,<Estado>,<Município>` |
| Século XIX | `&c.recordYear1=on&f.recordYear0=1800` |
| Década | `&c.recordYear1=on&f.recordYear1=1900~1910` |

O número é o continente: 5 é Europa, 8 é América do Sul. Com `5,Brazil` vem zero. Codifique acentos e espaços.

O filtro por volume (`q.groupName=<número do filme>`) funcionou em uns volumes e foi ignorado em outros. Faça o teste de controle antes de confiar.

### Imagens

- Leia a imagem na própria página, com zoom. Para recortar, desenhe num `<canvas>` a imagem já carregada.
- Falha de `fetch` pode ser regra do navegador, e não restrição. Confirme abrindo a página do registro.
- 403 é restrição: anote e siga.

## Antenati

- A imagem abre com a página do próprio site carregada. Trabalhe de dentro dela.
- Cada livro tem um endereço `/ark:/12657/an_ua<N>/`. No HTML há um `manifest`, com a lista das imagens em ordem.
- Recorte pelo padrão IIIF: `/iiif/2/<imagem>/pct:x,y,largura,altura/900,/0/default.jpg`.
- Resposta 200 vazia é instabilidade: fim da fila.
- Busca por nome: `/search-nominative/?cognome=<S>&nome=<N>&localita=<L>&s_size=100&s_page=1`. O mesmo ato gera várias linhas, uma por pessoa.
- Busca de livros: `/search-registry/?localita=<L>&anno=<A>&s_size=100`.
- Depois de cerca de 120 páginas de detalhe seguidas, o site limitou o acesso. Fique bem abaixo disso.

**Achar o ato sem índice:** veja o alto de algumas páginas, leia o dia do ato e interpole. De três a cinco tentativas costumam bastar. Mostrar as margens de várias páginas lado a lado também funciona.

## Hospedaria

- O resultado está no texto da página: nome, sobrenome, idade, chegada, família, livro.
- O PDF segue `/uploads/portal/acervo/livros/pdfs/L<livro>_<página>.pdf`, com três dígitos cada.
- O site é lento: espere antes de repetir.

## Gaceta de Madrid

Busca por data, que inclui os anexos:

```text
https://www.boe.es/buscar/gazeta.php?campo[8]=FPU&dato[8][0]=AAAA-MM-DD&dato[8][1]=AAAA-MM-DD&page_hits=200&accion=Buscar
```
