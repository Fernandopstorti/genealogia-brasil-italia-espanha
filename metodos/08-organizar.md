# Organizar a pesquisa

O que não foi anotado será refeito. A pasta `minha-familia/` guarda tudo e não vai para o GitHub.

```bash
python ferramentas/iniciar.py
```

| Arquivo | Para quê |
|---|---|
| `DOSSIE.md` | Resumo: a árvore, o que a família contou, decisões, onde parou |
| `PAINEL.md` | Fila de pontas e situação de cada uma. Gerado pelo script, não edite |
| `fichas/` | Uma por pessoa: o que se sabe, fontes testadas, próximos passos, diário |
| `LIVROS.md` | Mapa de cada livro folheado |
| `PROPOSTAS.md` | O que está pronto para entrar na árvore, esperando o seu sim |
| `ALTERACOES.md` | O que mudou na árvore, com o valor anterior |
| `restritas.csv` | O que levar ao Centro FamilySearch |
| `documentos/` | Imagens: `1882_casamento_<sobrenome>_<lugar>.jpg` |

## Uma ficha por pessoa

```bash
python ferramentas/nova_ficha.py "Pietro Fontebella" --numero 40 --pais italia
```

A ficha já vem com as fontes do Brasil e do país. Situação de cada fonte: `FEITO`, `BLOQUEADO`, `N/A` com motivo, ou `A TESTAR`. Situação da ficha:

- **ABERTA:** ainda há fonte `A TESTAR`;
- **EM ANDAMENTO**;
- **ESGOTADA ONLINE:** tudo testado, com o que falta pedir em arquivo;
- **RESOLVIDA:** pais achados com prova.

## Diário

Uma entrada por sessão: buscas (fonte, grafias, período, lugar), achados com grau, negativos, bloqueios, próximo passo. **Negativo é resultado:** é o que impede a próxima conversa de repetir.

## Cada conversa com um assunto

Uma pessoa por conversa funciona melhor: a IA lê só a ficha dela e o guia do país. Contexto demais faz a IA misturar famílias.

## Vários agentes

- Divida por **site**, nunca dois no mesmo.
- Cada um grava só no próprio diário. Quem coordena atualiza fichas e painel.
- Dê uma lista fechada do que buscar e exija a lista do que foi feito.
- **Confira na imagem** o que o agente achou antes de contar para alguém. Já derrubamos "achados" assim.

## Cópia de segurança

`minha-familia/` não vai para o GitHub, então também não tem cópia lá. Copie a pasta para outro disco ou nuvem sua de vez em quando.
