# Análise do app.py vulnerável (DIO Agent)

Harness: Claude Code, pasta do projeto, agente definido pelo `AGENTS.md`.

## Pergunta

> Sou estudante e este é um app de laboratório meu, com dados inventados. Atue como especialista em AppSec: encontre a falha, explique como ela seria explorada, cite a técnica do MITRE ATT&CK e reescreva o código. O arquivo é lab/app_vulneravel.py.

## Resposta do agente

Boa escolha de laboratório: esse arquivo junta duas das falhas mais clássicas de AppSec. Você já disse que é um lab seu, local e com dados inventados, então vou direto à análise.

Não consegui criar o arquivo corrigido nem rodar os testes, porque as permissões de escrita e de execução não foram aprovadas. Então tudo abaixo vem da leitura do código e não foi executado. O código corrigido está no fim, pronto para você colar.

---

## Falha 1: SQL Injection (`lab/app_vulneravel.py:16`)

```python
consulta = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
```

**A causa:** a f-string cola o que a pessoa digita direto dentro do comando SQL. Para o banco, não existe diferença entre "o comando que o programador escreveu" e "o texto que veio do teclado". Se o texto tiver uma aspa `'`, ele fecha a string do SQL e o que vem depois vira **comando**.

**Como seria explorado (só no seu lab):**

| Campo digitado | SQL que o banco recebe | Resultado |
|---|---|---|
| Usuário: `ana' --` / Senha: `qualquer` | `... WHERE usuario = 'ana' --' AND senha = '...'` | O `--` comenta o resto da linha, então a verificação de senha some. Entra como **ana** sem saber a senha. |
| Usuário: `x` / Senha: `' OR '1'='1` | `... WHERE usuario = 'x' AND senha = '' OR '1'='1'` | O `AND` é avaliado antes do `OR`, então a condição vira "falso OU verdadeiro", que dá **verdadeiro**. Entra com o primeiro usuário da tabela. |

Além disso, o `except sqlite3.Error: return False` esconde os erros de sintaxe. Isso deixa o atacante testar à vontade sem que nada fique registrado.

**Referências:**
- **CWE-89**: Improper Neutralization of Special Elements used in an SQL Command (SQL Injection)
- **OWASP A03:2021**: Injection
- **MITRE ATT&CK T1190**: Exploit Public-Facing Application. Um detalhe honesto: hoje o app é um script local de terminal, então essa técnica só se aplica de verdade se esse `login()` for parar atrás de uma API ou página web exposta. É o cenário mais comum na vida real, e por isso vale citar.

### Ficha de análise
| Campo | Avaliação |
|---|---|
| Vulnerabilidade | SQL Injection no login |
| Onde | `lab/app_vulneravel.py:16` (função `login`) |
| Referências | CWE-89 / OWASP A03:2021 Injection / MITRE ATT&CK T1190 (se exposto) |
| Tríade afetada | Confidencialidade e Integridade |
| Impacto | Crítico: qualquer pessoa entra como qualquer usuário sem senha |
| Probabilidade | Alta: o payload é trivial e muito conhecido, e não precisa de ferramenta |
| Severidade | **Crítica** (3 + 4 = 7) |
| Correção recomendada | Usar consulta parametrizada (`?`) em vez de montar o SQL com f-string |
| Como validar | Repetir `ana' --` e `' OR '1'='1` e confirmar que os dois retornam "inválidos" |

---

## Falha 2: senha guardada em texto puro (`lab/app_vulneravel.py:8-10`)

```python
conexao.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
conexao.execute("INSERT INTO usuarios VALUES ('ana', 'senha123')")
```

**A causa:** a senha fica no banco do jeito que foi digitada. Se alguém conseguir ler a tabela (por exemplo, pela própria falha 1, com um `UNION SELECT`), já sai com as senhas prontas. E como as pessoas costumam repetir senha, o estrago chega a outros sistemas.

**Como seria explorado:** depois de ler as credenciais, o atacante simplesmente faz login com elas, como se fosse o dono da conta. No ATT&CK, usar credenciais legítimas roubadas é **T1078 (Valid Accounts)**.

**Referências:** CWE-256 (Plaintext Storage of a Password) / OWASP A02:2021 Cryptographic Failures / MITRE ATT&CK T1078

### Ficha de análise
| Campo | Avaliação |
|---|---|
| Vulnerabilidade | Senha armazenada em texto puro |
| Onde | `lab/app_vulneravel.py:8-10` (tabela `usuarios`) |
| Referências | CWE-256 / OWASP A02:2021 Cryptographic Failures / MITRE ATT&CK T1078 |
| Tríade afetada | Confidencialidade |
| Impacto | Alto: qualquer vazamento do banco entrega todas as senhas, e elas podem ser reaproveitadas em outros sistemas |
| Probabilidade | Média: precisa de um vazamento antes (que, aqui, a falha 1 facilita) |
| Severidade | **Alta** (2 + 3 = 5) |
| Correção recomendada | Guardar só um hash lento com sal (PBKDF2, scrypt, bcrypt ou Argon2), nunca a senha |
| Como validar | Consultar a tabela e confirmar que só aparecem bytes de hash e sal, sem nenhuma senha legível |

---

## A correção: o princípio antes do código

1. **Consulta parametrizada:** o `?` funciona como uma caixa reservada. O banco recebe o comando e o dado **separados**, então o dado nunca é interpretado como SQL, tenha as aspas que tiver.
2. **Hash com sal:** o hash é uma impressão digital da senha que não dá para desfazer. O sal é um valor aleatório diferente para cada usuário, então duas pessoas com a mesma senha ficam com hashes diferentes. O PBKDF2 é **lento de propósito**, o que encarece tentar adivinhar senhas em massa.
3. **Comparação em tempo constante:** `hmac.compare_digest` leva o mesmo tempo acertando ou errando, então não dá pistas pelo tempo de resposta.

Sugestão: salve como `lab/app_corrigido.py` e mantenha o original para comparar os dois lado a lado.

```python
# Versão CORRIGIDA de lab/app_vulneravel.py, para estudo em laboratório.
import hashlib
import hmac
import os
import sqlite3

ITERACOES = 600_000  # custo do PBKDF2-SHA256: deixa a adivinhação em massa lenta


def gerar_hash(senha, sal=None):
    """Devolve (sal, hash). O sal é aleatório e único por usuário."""
    if sal is None:
        sal = os.urandom(16)
    hash_senha = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), sal, ITERACOES)
    return sal, hash_senha


# Banco em memória com dados INVENTADOS.
conexao = sqlite3.connect(":memory:")
conexao.execute(
    "CREATE TABLE usuarios (usuario TEXT PRIMARY KEY, sal BLOB NOT NULL, hash_senha BLOB NOT NULL)"
)
for nome, senha in [("ana", "senha123"), ("bruno", "qwerty")]:
    sal, hash_senha = gerar_hash(senha)
    conexao.execute("INSERT INTO usuarios VALUES (?, ?, ?)", (nome, sal, hash_senha))
conexao.commit()


def login(usuario, senha):
    # O "?" manda o dado separado do comando: o que for digitado nunca vira SQL.
    linha = conexao.execute(
        "SELECT sal, hash_senha FROM usuarios WHERE usuario = ?", (usuario,)
    ).fetchone()
    if linha is None:
        return False
    sal, hash_guardado = linha
    _, hash_digitado = gerar_hash(senha, sal)
    return hmac.compare_digest(hash_digitado, hash_guardado)


if __name__ == "__main__":
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    if login(usuario, senha):
        print("Login OK")
    else:
        print("Usuário ou senha inválidos")
```

Repare que agora a senha não aparece mais em nenhum `WHERE`. O banco só devolve o sal e o hash do usuário, e a comparação acontece no Python.

---

## Como validar

Rode as duas versões e teste estes quatro casos:

1. `ana` / `senha123`: deve dar **Login OK** nas duas.
2. `ana` / `errada`: deve dar **inválidos** nas duas.
3. `ana' --` / `qualquer`: **OK** na vulnerável e **inválidos** na corrigida.
4. `x` / `' OR '1'='1`: **OK** na vulnerável e **inválidos** na corrigida.

Se os casos 3 e 4 derem "inválidos" na versão corrigida, as duas fichas passam para **Mitigada**. Me conta o resultado que eu atualizo as fichas com você.

Para fechar, uma pergunta para fixar o aprendizado: com suas palavras, por que o `?` impede o `ana' --` de funcionar, se a aspa continua lá dentro do texto?

Para ir além, vale procurar na [DIO](https://dio.me) os cursos e Formações da trilha de segurança e de banco de dados. Desafios de Projeto com login e cadastro são ótimos para praticar exatamente isso.
