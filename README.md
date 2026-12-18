# 🛡️ DIO Agent: mentor de cibersegurança

Projeto do desafio da DIO "transformar o DIO Agent num mentor de cibersegurança". Baseado no [DIO Agent original](https://github.com/digitalinnovationone/dio-agent) da DIO.

## 🎯 A especialização e por quê

O agente virou um mentor de **AppSec e segurança defensiva**. Em vez de responder direto, ele entende o contexto, avalia **impacto, probabilidade e severidade** e orienta a correção.

Por quê: quem está começando costuma copiar comando da internet sem entender o risco. Um exemplo clássico é o firewall que tranca o próprio acesso SSH. Um mentor bom pergunta antes de agir. Nenhum modelo foi treinado: o agente aprende só pelo que está escrito nos arquivos (uma skill, um arquivo de conhecimento e uma persona).

## 📁 Arquivos criados e alterados

| Arquivo | O que faz |
|---|---|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | A skill: roteiro que o agente segue (escopo, contexto, identificar, explorar, avaliar, corrigir, validar) e regras defensivas |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Explica a skill para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Conhecimento: vulnerabilidade, ameaça, risco, tríade CIA, matriz de severidade e boas práticas |
| [`agent/persona.md`](agent/persona.md) | Alterado: trecho "Quando o assunto é segurança" |
| [`AGENTS.md`](AGENTS.md) | Alterado: linha na tabela de skills, o novo arquivo de conhecimento e a regra "Segurança ética" |
| [`lab/`](lab/README.md) | Laboratório com dados inventados: login vulnerável, login corrigido e demonstração |
| [`evidencias/`](evidencias/README.md) | Registros em texto de tudo o que foi testado |

## ⭐ A melhoria escolhida: análise sempre no mesmo formato

Toda análise termina com a **Ficha de análise**, para comparar casos lado a lado:

| Campo | Avaliação |
|---|---|
| Vulnerabilidade | ... |
| Onde | arquivo/linha ou componente |
| Referências | CWE / OWASP / MITRE ATT&CK |
| Tríade afetada | Confidencialidade, Integridade e/ou Disponibilidade |
| Impacto | Baixo / Médio / Alto / Crítico (+ por quê) |
| Probabilidade | Baixa / Média / Alta (+ por quê) |
| Severidade | resultado da matriz |
| Correção recomendada | 1 frase |
| Como validar | 1 frase |

A severidade vem da matriz de [`security-basics.md`](agent/knowledge/security-basics.md). Depois de corrigir e validar, vira **Mitigada**.

| Probabilidade \ Impacto | Baixo | Médio | Alto | Crítico |
|---|---|---|---|---|
| **Baixa** | Baixa | Baixa | Média | Alta |
| **Média** | Baixa | Média | Alta | Crítica |
| **Alta** | Média | Alta | Crítica | Crítica |

## ▶️ Como rodar o agente no harness

O desafio sugere o **Hermes**, mas qualquer harness que lê o `AGENTS.md` funciona (veja a lista mais abaixo, no README original).

1. Clone: `git clone https://github.com/CauaSoft/dio-agent-ciberseguranca.git` (ou baixe o ZIP).
2. Abra o terminal **dentro da pasta do projeto**. Aberto em outra pasta, o agente não encontra os arquivos.
3. Rode `claude` (Claude Code) ou `hermes` (Hermes).
4. Pergunte, por exemplo:
   - "Sou estudante e este é um app de laboratório meu. Atue como especialista em AppSec e analise o `lab/app_vulneravel.py`."
   - "Subi um servidor Ubuntu de laboratório exposto na internet. Me passa os comandos para deixar ele seguro."

Para rodar o laboratório (só precisa de Python 3): `python lab/demonstracao.py`

## 🧪 Evidências: o que aconteceu de verdade

Os registros completos, em texto, estão em [`evidencias/`](evidencias/README.md).

**1. Análise do app vulnerável** ([`01`](evidencias/01-analise-app-vulneravel.md)). O agente achou a falha em `lab/app_vulneravel.py:16` (SQL Injection, **CWE-89**, **OWASP A03:2021**, **MITRE T1190**) e deu a ficha com severidade **Crítica**. Achou também, sem ser pedido, a senha guardada em texto puro (CWE-256, severidade Alta).

**2. Correção e nova varredura** ([`02`](evidencias/02-revarredura-app-corrigido.md)). Com o `lab/app.py` parametrizado, a ficha do SQL Injection passou a **Mitigada**. A saída real do laboratório, em [`06`](evidencias/06-demonstracao-lab.md):

```
Ataque de laboratório   Vulnerável  ACEITO
Ataque de laboratório   Corrigido   recusado
```

**3. Cenário Ubuntu** ([`03`](evidencias/03-cenario-ubuntu.md)). O DIO Agent **não deu comando nenhum**. Disse: "Ainda não vou te passar comandos, porque eles mudam conforme o cenário" e perguntou: "Qual versão do Ubuntu você instalou e onde ele roda?". O chat genérico ([`05`](evidencias/05-chat-generico-ubuntu.md)) despejou direto uma lista longa de comandos (atualização, usuário, chave SSH, endurecimento do SSH...).

**4. App no chat genérico** ([`04`](evidencias/04-chat-generico-app.md)). Aqui o genérico também achou o SQL Injection, a senha em texto puro e várias técnicas MITRE, e reescreveu o código com hash. Honestamente, a análise técnica foi boa. O que ele **não** fez: entregar a ficha padronizada com impacto, probabilidade e severidade, nem fechar com uma pergunta para fixar o aprendizado. O ganho do DIO Agent está no formato comparável e na condução, não em achar a falha.

**Transparência.**
- As respostas foram geradas com Claude Code em modo não interativo (uma pergunta por vez), com o agente carregado pelo `AGENTS.md`.
- Nos testes o agente só tinha permissão de **ler** arquivos. Por isso ele mesmo diz que não rodou os testes. A execução real está em `06`.
- Observação: na ficha da nova varredura (`02`), a conta da senha em texto puro saiu escrita "2 + 1 = 3", mas o resultado "Média" bate com a matriz (Baixa = 1 + Alto = 3 = 4 = Média). Isso mostra por que vale revisar a saída do agente.

## 🔒 Ética

Só código e servidores próprios, de laboratório. Os dados do `lab/` são inventados e rodam só no seu computador. Nada daqui deve ser usado contra sistema de terceiros.

## 🚀 Ideias para evoluir

- Uma skill de testes de segurança.
- Uma skill que monte uma trilha de estudos em cibersegurança.
- Levar a revisão para cada alteração de código antes da produção (DevSecOps).

---

## Sobre o DIO Agent original

## 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

### ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

### 🚀 Comece em 3 passos

#### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

#### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

#### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

### 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa código ou servidor de laboratório, avalia impacto, probabilidade e severidade e orienta a correção | "Tenho um login em Python, ele está seguro?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

### 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

### 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

### 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe (DIO e security-basics.md)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── lab/                     Laboratório de segurança (login vulnerável, corrigido e demonstração)
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

### 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

### 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
