# Laboratório de segurança

Esta pasta é um laboratório para estudar SQL Injection. Tudo aqui usa dados inventados e roda só no seu computador. Não use nada disto em sistema real.

## Arquivos

- `app_vulneravel.py`: login que monta o SQL juntando o texto digitado. É vulnerável de propósito.
- `app.py`: o mesmo login corrigido com consulta parametrizada (`?`).
- `demonstracao.py`: roda três testes nas duas versões (login certo, senha errada e o ataque clássico) e mostra o resultado numa tabela.

## Como rodar

Precisa só do Python 3, sem instalar nada. Na raiz do projeto:

```
python lab/demonstracao.py
```

Para testar na mão, rode `python lab/app_vulneravel.py` e, no campo usuário, digite `' OR '1'='1' --`. Depois repita com `python lab/app.py` e compare.

Peça ao DIO Agent para analisar o `app_vulneravel.py` e use a skill de análise de vulnerabilidades (`skills/vulnerability-analysis/`).
