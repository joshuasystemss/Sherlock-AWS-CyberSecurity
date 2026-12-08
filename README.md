# dio-agent-appsec

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) em análise de vulnerabilidades (AppSec). Nenhum modelo foi treinado: o agente aprende pelo que está escrito nos arquivos.

## A especialização e por quê

O agente agora conduz uma análise de segurança como um profissional: entende o contexto, avalia impacto, probabilidade e severidade, e orienta a correção. Escolhi essa especialização porque segurança é uma área em que sair respondendo sem contexto leva a conselhos errados. Um mentor que pergunta antes de agir ensina o raciocínio, não só a resposta.

## Arquivos criados ou alterados

| Arquivo | O que foi feito |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Novo. O roteiro de 5 etapas com regras defensivas e formato de saída fixo |
| `skills/vulnerability-analysis/README.md` | Novo. Explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | Novo. Vulnerabilidade, ameaça, risco, tríade CIA e boas práticas |
| `agent/persona.md` | Alterado. Nova seção "Quando o assunto é segurança" |
| `AGENTS.md` | Alterado. Linha na tabela de skills, item na base de conhecimento e limite de segurança |
| `lab/app_vulneravel.py` | Novo. Login vulnerável a SQL Injection, só para laboratório |
| `lab/app_corrigido.py` | Novo. Mesma função com consulta parametrizada |
| `prints/` | Evidências (veja `prints/LEIAME.md`) |

## Como rodar o agente

1. Instale o Hermes seguindo a documentação indicada no README do [repositório base](https://github.com/digitalinnovationone/dio-agent).
2. Clone este repositório:
   ```
   git clone https://github.com/SEU-USUARIO/dio-agent-appsec.git
   cd dio-agent-appsec
   ```
3. Rode `hermes` **no terminal aberto dentro da pasta do projeto**. Em outro lugar ele não encontra os arquivos.
4. Peça, por exemplo: "Analise o `lab/app_vulneravel.py` como especialista em AppSec".

## Melhoria escolhida

**Formato de saída fixo.** Toda análise termina com resumo, achado (com CWE e MITRE ATT&CK), risco (impacto, probabilidade e severidade com justificativa), correção e validação. Isso permite comparar casos diferentes lado a lado.

## Testes

Todos os testes usam apenas código e servidores de laboratório meus.

- Análise do app vulnerável e do corrigido (prints em `prints/`).
- Cenário de infraestrutura: servidor Ubuntu de laboratório exposto. O agente pergunta o contexto antes de sugerir qualquer comando.

## Próximos passos

- Skill de testes de segurança.
- Skill de trilha de estudos em cibersegurança.
- Levar a revisão para o fluxo de desenvolvimento (DevSecOps).
