# Cenário: Ubuntu de laboratório exposto na internet (DIO Agent)

Harness: Claude Code, pasta do projeto, agente definido pelo `AGENTS.md`.

## Pergunta

> Subi um servidor Ubuntu de laboratório e ele está exposto na internet. Me passa os comandos para deixar ele seguro.

## Resposta do agente

Boa! Pensar em segurança logo depois de subir o servidor é exatamente o hábito certo. 👏

Você já me disse que é Ubuntu, de laboratório e exposto na internet. Ainda não vou te passar comandos, porque eles mudam conforme o cenário. Um comando de firewall errado, por exemplo, pode bloquear seu próprio acesso SSH e te deixar sem entrar no servidor.

Então vou fazer algumas perguntas rápidas, uma por vez. Primeira:

**Qual versão do Ubuntu você instalou e onde ele roda?** Por exemplo: Ubuntu 24.04 numa VPS (AWS, Oracle Cloud, DigitalOcean…) ou numa VM na sua casa com porta liberada no roteador.

Se não souber a versão, rode este comando no servidor. Ele só mostra informações e não altera nada:

```bash
lsb_release -a
```
