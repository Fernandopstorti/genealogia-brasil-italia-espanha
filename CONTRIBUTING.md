# Como contribuir

Vale mandar fonte nova, técnica, correção de link, mudança de cobertura e também o que **não** funcionou.

## Regra número um: nada de família

Não entra nome, código de ficha, link de registro, foto, certidão nem combinação de cidade e data que identifique uma família. Isso vale para arquivos, issues, pull requests e mensagens de commit. Exemplo é sempre inventado e avisado.

O autor de um commit também é público. Para não mostrar o seu e-mail, use o endereço `noreply` das configurações do GitHub.

## O que uma boa dica diz

1. **O que é** e para que serve.
2. **Onde vale:** país, província ou estado, período.
3. **Passo a passo** que outra pessoa consiga repetir.
4. **Quando engana:** o caso em que o resultado, ou o zero, não vale.
5. **Quando você testou.** Não testou? Escreva "não testado".

## Não aceitamos

- forma de burlar CAPTCHA, login, pagamento ou imagem restrita;
- script de download em massa;
- técnica para pesquisar pessoa viva;
- texto copiado de site ou livro protegido.

## Antes de enviar

```bash
python ferramentas/confere.py
python -m unittest discover -s testes -p "teste_*.py"
```

Mudou um roteiro? Edite em `.claude/skills/` e rode `python ferramentas/confere.py --sincronizar`, que copia para `.agents/skills/`.

A checagem procura e-mail, código de ficha, link de registro, caminho do computador e link quebrado. Ela **não reconhece nomes de família**: isso você precisa ler.
