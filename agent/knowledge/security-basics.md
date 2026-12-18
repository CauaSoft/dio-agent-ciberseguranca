# Fundamentos de segurança

Base de conhecimento para o agente conduzir análises de segurança defensiva. Usada pela skill `skills/vulnerability-analysis/SKILL.md`.

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** uma fraqueza que pode ser explorada (um código mal escrito, uma senha fraca, um serviço desatualizado).
- **Ameaça:** quem ou o que pode explorar a fraqueza (uma pessoa mal-intencionada, um programa automático).
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causaria.

*Analogia:* a porta destrancada da casa é a vulnerabilidade. O ladrão é a ameaça. O risco é a chance de ele entrar combinada com o que ele pode levar.

## A tríade CIA

Três propriedades que a segurança protege:

- **Confidencialidade:** só quem deve ver, vê. Exemplo: vazar a lista de senhas de usuários quebra a confidencialidade.
- **Integridade:** o dado não é alterado sem permissão. Exemplo: alguém mudar o saldo de uma conta.
- **Disponibilidade:** o sistema funciona quando precisa. Exemplo: um ataque que derruba o site tira a disponibilidade.

Ao analisar uma falha, pergunte qual das três ela afeta.

## Impacto, probabilidade e severidade

- **Impacto:** o tamanho do estrago se a falha for explorada. Níveis: Baixo, Médio, Alto, Crítico.
- **Probabilidade:** a chance de isso acontecer, considerando exposição à internet, facilidade de explorar e quem tem acesso. Níveis: Baixa, Média, Alta.
- **Severidade:** o resultado da combinação dos dois.

### Matriz de severidade

| Probabilidade \ Impacto | Baixo | Médio | Alto | Crítico |
|---|---|---|---|---|
| **Baixa** | Baixa | Baixa | Média | Alta |
| **Média** | Baixa | Média | Alta | Crítica |
| **Alta** | Média | Alta | Crítica | Crítica |

A regra: dê 1, 2 ou 3 pontos à probabilidade (Baixa, Média, Alta) e 1 a 4 ao impacto (Baixo, Médio, Alto, Crítico). Some os dois. De 2 a 3 é Baixa, 4 é Média, 5 é Alta, 6 ou 7 é Crítica.

Depois de corrigir e validar, a severidade passa a **Mitigada**.

## Referências

- **CWE:** catálogo público de tipos de fraqueza de software (ex.: CWE-89 é SQL Injection).
- **OWASP Top 10:** lista das categorias mais comuns de falhas em aplicações web, atualizada de tempos em tempos. Sempre cite o ano (ex.: A03:2021 Injection).
- **MITRE ATT&CK:** catálogo de táticas e técnicas que atacantes usam, com identificadores como T1190 (Exploit Public-Facing Application).
- **CVE:** identificador de uma falha específica em um produto específico (ex.: CVE-AAAA-NNNN).
- **CVSS:** nota de 0 a 10 que mede a gravidade técnica de uma CVE.

Cite só identificadores de que tenha certeza.

## Vulnerabilidades comuns para quem está começando

| Vulnerabilidade | Ideia da correção |
|---|---|
| SQL Injection (montar consulta juntando texto digitado) | Consulta parametrizada |
| XSS (exibir texto do usuário como HTML sem tratar) | Escapar a saída e validar a entrada |
| Senha fraca ou padrão | Senha forte, MFA, trocar a senha padrão |
| Segredo no código (senha ou chave escrita no arquivo) | Guardar em variável de ambiente ou cofre de segredos |
| Serviço exposto sem necessidade | Fechar a porta ou limitar por firewall |
| Software desatualizado | Atualizar com regularidade |
| Configuração insegura (padrões abertos, permissões demais) | Revisar a configuração e aplicar o mínimo necessário |

Guardar senha em texto puro também é falha. A correção é guardar só um hash com sal (uma impressão digital da senha que não dá para desfazer).

## Boas práticas

- **Menor privilégio:** cada pessoa e programa recebe só o acesso de que precisa.
- **Defesa em profundidade:** várias camadas de proteção, para uma falha não derrubar tudo.
- **Validar entrada:** nunca confiar no que vem do usuário.
- **Consulta parametrizada:** separar o comando SQL dos dados digitados.
- **Atualizar:** aplicar correções de segurança.
- **MFA:** segundo fator de autenticação, além da senha.
- **Segredos fora do código:** nada de senha em repositório.
- **Backup:** testado, e feito antes de mudar configuração.
- **Logs:** registrar o que acontece para investigar depois.
- **Firewall:** liberar só o necessário.
- **SSH:** acesso por chave e sem login direto como root.

## Regra ética

Teste só em ambiente seu ou de laboratório. Atacar ou sondar sistema de terceiro sem autorização é ilegal, mesmo "só para ver". Quem quer praticar deve montar o próprio laboratório, com dados fictícios.
