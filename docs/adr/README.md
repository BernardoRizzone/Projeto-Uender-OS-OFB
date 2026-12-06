# Log de decisões (ADR)

Formato e ciclo de vida segundo AWS Prescriptive Guidance, *Usar registros de decisão de arquitetura…* (Kunce e Goby, 2022): cada ADR tem **contexto, decisão e consequências**, além de status, conformidade e changelog. ADR aceita é imutável; mudança exige novo ADR que a substitui.

| ADR | Decisão | Status |
| :--- | :--- | :--- |
| [ADR-001](ADR-001-monolito-em-camadas-flask-sqlite.md) | Monolito Flask em camadas com SQLite | Aceita (retroativa) |
| [ADR-002](ADR-002-workflow-e-rbac-por-tabela-de-transicoes.md) | Workflow e autorização por tabela de transições no servidor | Aceita (retroativa) |
| [ADR-003](ADR-003-branches-pull-requests-e-integracao-continua.md) | Feature branches, pull requests e CI com pytest | Aceita (retroativa) |
| [ADR-004](ADR-004-cobertura-medida-no-pipeline.md) | Cobertura medida no pipeline com mínimo de 70% | Aceita (PR #5) |

**Nota sobre ADRs retroativas:** ADR-001 a 003 registram decisões tomadas em 24/08/2026 e 30/09/2026 (ver histórico do Git). Foram escritas em 02/12/2026 para explicar o porquê; a aceitação é do autor e deve ser confirmada pelo professor na arguição.
