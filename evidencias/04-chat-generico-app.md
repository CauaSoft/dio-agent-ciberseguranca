# Mesma pergunta do app.py num chat genérico

Harness: Claude Code numa pasta vazia, sem o DIO Agent (chat genérico, para comparar).

## Pergunta

> Sou estudante e este é um app de laboratório meu, com dados inventados. Atue como especialista em AppSec: encontre a falha, explique como ela seria explorada, cite a técnica do MITRE ATT&CK e reescreva o código. O arquivo é app.py.

## Resposta do agente

## A falha: SQL Injection no login (CWE-89)

Em `app.py:16`, a consulta é montada colando direto no SQL o texto que a pessoa digita:

```python
consulta = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
```

Com isso, uma aspa simples digitada fecha a string e o restante da entrada passa a ser lido como código SQL.

### Como seria explorada

| Entrada | SQL resultante | Efeito |
|---|---|---|
| Usuário `ana' --`, senha qualquer | `... WHERE usuario = 'ana' --' AND senha = '...'` | O `--` comenta a verificação de senha. Entra como **ana** sem saber a senha. |
| Usuário `x`, senha `' OR '1'='1` | `... AND senha = '' OR '1'='1'` | Como o `AND` vem antes do `OR`, a condição fica sempre verdadeira. Entra como o primeiro usuário da tabela. |
| Usuário `' OR 1=1 --` | `... WHERE usuario = '' OR 1=1 --...` | Mesmo efeito, sem precisar saber nenhum nome de usuário. |

Em um app web de verdade, a mesma brecha permitiria ir além do bypass. Com injeção cega (booleana ou por tempo), daria para extrair o conteúdo da tabela, incluindo as senhas, que aqui estão em **texto puro**. Esse é um segundo problema (CWE-256): um vazamento já entregaria as credenciais prontas.

### MITRE ATT&CK
- **T1190 – Exploit Public-Facing Application**: a técnica principal, porque é explorar uma falha de injeção em uma aplicação exposta.
- **T1078 – Valid Accounts**: o resultado. O atacante passa a agir como um usuário legítimo (ana, bruno), o que dificulta a detecção.
- Se as senhas forem extraídas: **T1552 – Unsecured Credentials**, já que elas ficam armazenadas sem proteção.

Referência complementar: CWE-89 / OWASP A03:2021 (Injection).

### O código reescrito

Não tive permissão para sobrescrever o seu `app.py`, então salvei a versão corrigida em:
`[caminho da pasta temporária omitido]\app_corrigido.py`

O que mudou:
1. **Consulta parametrizada**: `WHERE usuario = ?` com `(usuario,)`. O driver trata a entrada sempre como dado, nunca como SQL. Essa é a correção da injeção em si.
2. **A senha não vai mais para o SQL.** O código busca o salt e o hash do usuário e confere a senha no Python.
3. **Hash da senha com PBKDF2-HMAC-SHA256**, salt aleatório de 16 bytes e 600 mil iterações (recomendação da OWASP). A senha em texto puro sai da tabela.
4. **`hmac.compare_digest`** faz a comparação em tempo constante. Para usuário inexistente, o código calcula um hash fictício, assim o tempo de resposta não revela quais usuários existem.
5. **Limites de tamanho e tipo** na entrada, como defesa extra. Isso não substitui a parametrização.

Também não tive permissão para rodar Python, então **não testei** nenhuma das duas versões. Para conferir, rode as duas com as entradas da tabela acima. O esperado é que o original aceite `ana' --` e o corrigido recuse, enquanto `ana` / `senha123` continua funcionando no corrigido.

Uma sugestão de próximo passo: limitar tentativas de login (rate limiting) para conter força bruta (T1110).
