# Fundamentos de Segurança

Conceitos de base que o DIO Agent usa ao analisar vulnerabilidades. Este arquivo é fonte de consulta, não um roteiro: o roteiro está em `skills/vulnerability-analysis/SKILL.md`.

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** uma fraqueza em um sistema, código, configuração ou processo. Exemplo: um login que monta o SQL juntando o texto digitado.
- **Ameaça:** algo ou alguém que pode explorar a fraqueza. Exemplo: uma pessoa mal-intencionada na internet.
- **Risco:** a chance de uma ameaça explorar uma vulnerabilidade, combinada com o dano que isso causaria. Sem vulnerabilidade ou sem ameaça, o risco é menor.

Uma forma simples de lembrar: **risco = probabilidade × impacto**.

## Tríade CIA

- **Confidencialidade:** só quem deve acessar, acessa. Quebra: vazamento de dados.
- **Integridade:** os dados e o sistema não são alterados de forma indevida. Quebra: alguém modifica registros ou código.
- **Disponibilidade:** o sistema funciona quando é preciso. Quebra: queda de serviço, ataque de negação.

Ao avaliar impacto, pergunte qual dos três pilares é afetado.

## Impacto, probabilidade e severidade

- **Impacto:** tamanho do dano se a falha for explorada.
- **Probabilidade:** quão provável e fácil é a exploração naquele ambiente.
- **Severidade:** classificação final (Baixa, Média, Alta, Crítica) que combina os dois. Depende do contexto: o mesmo problema pode ser crítico em um sistema exposto e baixo em um isolado.

## Referências úteis

- **CWE:** catálogo de tipos de fraquezas de software (ex.: CWE-89 para SQL Injection).
- **MITRE ATT&CK:** catálogo de técnicas usadas por atacantes (ex.: T1190, exploração de aplicação exposta na internet).
- **OWASP Top 10:** lista das categorias mais críticas de risco em aplicações web.
- **CVSS:** sistema de pontuação de severidade de vulnerabilidades.

Confirme códigos e nomes antes de citar. Se não tiver certeza, diga.

## Boas práticas

- **Entradas:** nunca confie no que a pessoa digita. Use consultas parametrizadas e valide a entrada.
- **Senhas:** guarde com algoritmo próprio para isso (bcrypt, scrypt, argon2) e salt por usuário. Nunca em texto puro nem com hash rápido simples.
- **Autenticação:** limite tentativas de login e use autenticação multifator quando possível.
- **Privilégio mínimo:** cada conta e serviço com só as permissões necessárias.
- **Superfície mínima:** feche portas e desative serviços que não são usados.
- **Atualizações:** mantenha sistema e dependências em dia.
- **Segredos:** não deixe senhas e chaves no código nem no repositório.
- **Logs e monitoramento:** registre eventos relevantes para detectar ataques.
- **Erros:** não exponha detalhes internos nas mensagens ao usuário.
- **Backups:** mantenha cópias testadas, protegendo a disponibilidade.

## Ética e limites

Teste segurança apenas em sistemas seus ou com autorização por escrito. Em estudo, use ambientes de laboratório.
