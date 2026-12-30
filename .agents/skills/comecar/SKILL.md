---
name: comecar
description: Primeira conversa da pesquisa de família, com ou sem documentos. Use quando a pessoa colar o link deste repositório, disser "vamos iniciar minha genealogia", "vamos começar", "quero montar minha árvore", ou quando a pasta minha-familia ainda não existir.
---

# Começar

Já existe `minha-familia/DOSSIE.md`, ou a pessoa colou um dossiê? Leia, diga onde parou e continue. O resto é para a primeira vez.

## 1. A primeira resposta já são perguntas

Não resuma o repositório, não fale de pastas e não peça para instalar nada. Pule o que ela já contou. Mais ou menos assim:

> Vamos montar a história da sua família. Me conte o que souber, do jeito que lembrar. "Acho que" vale, e o que não souber pode pular:
>
> 1. **Pais e avós.** Como se chamam ou chamavam seus pais e seus quatro avós? De que cidade eram? Sabe algum bisavô?
> 2. **Quem já faleceu,** e mais ou menos quando e onde?
> 3. **De fora.** Alguém veio da Itália, da Espanha ou de outro país? O que a família conta?
> 4. **Papéis.** Há certidão, foto antiga ou documento em casa? Se não há, sem problema: a gente começa sem.
> 5. **O mais velho da família.** Com quem dá para conversar?

## 2. Mostre a árvore e o primeiro passo

Assim que ela responder:

1. Desenhe a árvore com o que ela contou, marcando tudo como **relato**.
2. Pergunte só o que faltou e muda a busca. No máximo duas perguntas.
3. Escolha o caminho:

| Ela tem | Faça |
|---|---|
| Só nomes, ou quase nada | `metodos/00-comecar-do-zero.md`. Diga em que degrau ela está e qual é o próximo documento |
| Alguns papéis | Roteiro `ler-documento` para cada um. Depois, a primeira ligação sem prova |
| Árvore em site ou programa | Peça o GEDCOM e rode `python ferramentas/pontas.py ARQUIVO --raiz ID`, ou leia a árvore com ela |
| O nome do imigrante | Confirme a ligação no Brasil, depois a chegada (`fontes/brasil.md`), depois o país |

## 3. Faça uma busca já na primeira conversa

Não termine só com lição de casa.

- **Você navega?** Procure os falecidos que ela citou, pelo casal e pelo lugar. Antes de usar a conta dela em algum site, combine o modo de acesso (`AGENTS.md`).
- **Não navega?** Entregue uma busca pronta: endereço, campos, três ou quatro grafias e o que olhar no resultado.

Enquanto isso, ela pode falar com o parente mais velho. Entregue de três a cinco perguntas tiradas dos buracos da árvore.

## 4. Guarde

Grava arquivos? Crie `minha-familia/` com `python ferramentas/iniciar.py` e escreva o dossiê **antes** de responder. Está só com o link? Baixe o repositório primeiro, numa pasta nova.

Só conversa? No fim, entregue o dossiê num bloco (modelo em `modelos/DOSSIE.md`) e diga: "guarde este texto; na próxima vez, cole junto com o link".

## 5. Feche com clareza

Três coisas: o que já se sabe, **um** próximo passo com o motivo, e a pergunta que mais destrava. Se há busca que você mesmo pode fazer, faça em vez de perguntar.
