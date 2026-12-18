# Evidências

Registros em texto do que foi testado com o DIO Agent. Os testes usam só o código de laboratório da pasta [`lab/`](../lab/README.md).

| Arquivo | O que prova |
|---|---|
| [`01-analise-app-vulneravel.md`](01-analise-app-vulneravel.md) | O agente achou o SQL Injection (linha 16) e a senha em texto puro, citou CWE, OWASP e MITRE e entregou as fichas |
| [`02-revarredura-app-corrigido.md`](02-revarredura-app-corrigido.md) | Nova varredura do código corrigido: ficha "Mitigada" para o SQL Injection |
| [`03-cenario-ubuntu.md`](03-cenario-ubuntu.md) | Num servidor Ubuntu exposto, o agente pergunta o contexto antes de dar qualquer comando |
| [`04-chat-generico-app.md`](04-chat-generico-app.md) | Mesma pergunta do app num chat genérico, sem o DIO Agent, para comparar |
| [`05-chat-generico-ubuntu.md`](05-chat-generico-ubuntu.md) | Mesmo cenário Ubuntu num chat genérico: lista de comandos sem perguntar o contexto |
| [`06-demonstracao-lab.md`](06-demonstracao-lab.md) | Saída real de `python lab/demonstracao.py`: o ataque passa na versão vulnerável e é recusado na corrigida |

Nota: as respostas dos arquivos 01 a 05 foram geradas com Claude Code em modo não interativo, e o agente só podia ler arquivos (por isso ele diz que não rodou os testes).
