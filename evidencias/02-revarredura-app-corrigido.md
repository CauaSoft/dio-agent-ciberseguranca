# Nova varredura depois da correção (DIO Agent)

Harness: Claude Code, pasta do projeto, agente definido pelo `AGENTS.md`.

## Pergunta

> Corrigi o login trocando pela consulta parametrizada. O arquivo novo é lab/app.py (mesmo laboratório). Faça uma nova varredura e confirme se o SQL Injection foi mitigado.

## Resposta do agente

Parabéns, a correção está certa. Analisei o `lab/app.py` lendo o código. Tentei rodar o `lab/demonstracao.py` para testar na prática, mas o comando ficou esperando sua aprovação e não rodou. Então, por enquanto, a confirmação vem só da leitura do código.

## O que mudou

| | `app_vulneravel.py:16` | `app.py:16-18` |
|---|---|---|
| Como monta a consulta | f-string que junta o texto digitado ao SQL | Marcadores `?` e os valores passados à parte em `(usuario, senha)` |
| O que acontece com `' OR '1'='1' --` | Vira parte do comando e o login passa | É tratado como um nome de usuário literal. Ninguém se chama assim, então o login é recusado |

Procurei no arquivo outros jeitos de montar SQL com texto (f-string, `%s`, `.format()`, `executescript`). Só aparecem os `execute` fixos das linhas 7 a 9, que criam o banco com dados fictícios e não recebem nada do usuário. A única consulta que recebe entrada é a da linha 18, e ela está parametrizada.

### Ficha de análise (SQL Injection, nova varredura)
| Campo | Avaliação |
|---|---|
| Vulnerabilidade | SQL Injection no login |
| Onde | `lab/app.py`, linhas 16-18, função `login` |
| Referências | CWE-89 / OWASP A03:2021 Injection / MITRE ATT&CK T1190 |
| Tríade afetada | Nenhuma no momento (antes: Confidencialidade e Integridade) |
| Impacto | Não se aplica: a entrada não chega mais ao comando SQL |
| Probabilidade | Não se aplica: o vetor de injeção foi removido |
| Severidade | **Mitigada** (falta a confirmação pelo teste de laboratório) |
| Correção recomendada | Já aplicada: consulta parametrizada |
| Como validar | Rodar `python lab/demonstracao.py` e ver "Ataque de laboratório / Corrigido → recusado" |

## A falha que continua no código

O próprio comentário da linha 5 já aponta isso: as senhas estão em **texto puro**. Se alguém conseguir ler o banco (por um backup vazado, por exemplo), vê todas as senhas direto. Isso é outro problema e não tem a ver com SQL Injection.

### Ficha de análise (senha em texto puro)
| Campo | Avaliação |
|---|---|
| Vulnerabilidade | Senha guardada em texto puro |
| Onde | `lab/app.py`, linhas 7-9 (tabela `usuarios`) |
| Referências | CWE-256 / OWASP A02:2021 Cryptographic Failures |
| Tríade afetada | Confidencialidade |
| Impacto | Alto: quem lê o banco fica com todas as senhas, que muita gente repete em outros sites |
| Probabilidade | Baixa: o banco fica só na memória, em laboratório e sem exposição |
| Severidade | Média (2 + 1 = 3 → pela tabela, Baixa×Alto = **Média**) |
| Correção recomendada | Guardar só um hash com sal (ex.: `bcrypt` ou `hashlib.scrypt`) e comparar no Python, não no `WHERE` |
| Como validar | Abrir a tabela e confirmar que nenhuma senha aparece legível, e que o login certo continua passando |

## Próximo passo

Para fechar a validação, rode isto no terminal, na pasta do projeto:

```
python lab/demonstracao.py
```

O esperado é que a linha **"Ataque de laboratório / Corrigido"** mostre **recusado**, e que "Login certo / Corrigido" continue **ACEITO**.

Enquanto isso, uma pergunta para fixar o aprendizado: **com suas palavras, por que o `?` impede que o `' OR '1'='1' --` funcione?**
