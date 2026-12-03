# Modelagem do OS/OFB — arquitetura, dados e fluxo

> Derivada diretamente do código (`app.py`, `models.py`, `forms.py`, `config.py`). Se o código mudar, este arquivo deve mudar no mesmo PR (ver ADR-003).
> Os diagramas estão em Mermaid (o GitHub renderiza). Para a entrega em Bizagi/Miro, redesenhe estes mesmos diagramas: BPMN para o fluxo da seção 3 e UML para as seções 1, 2 e 4.

Referência: SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson, 2018, cap. 5 (modelagem) e cap. 6 (projeto de arquitetura).

## 1. Arquitetura (visão de componentes)

```mermaid
flowchart LR
  U[Navegador<br/>perfis: admin, gestor, fiscais, contratada] -->|HTTP| R
  subgraph Flask["Aplicação Flask (monolito)"]
    R[Rotas e regras de workflow<br/>app.py] --> F[Formulários e validação<br/>forms.py - WTForms + CSRF]
    R --> M[Modelos e persistência<br/>models.py - SQLAlchemy]
    R --> T[Apresentação<br/>templates/ + static/ - Jinja2]
    R --> L[Autenticação<br/>Flask-Login]
    C[Configuração<br/>config.py - variáveis de ambiente] -.-> R
  end
  M --> D[(SQLite<br/>os_ofb.db)]
```

Decisões associadas: ADR-001 (monolito em camadas), ADR-002 (workflow e RBAC por tabela).

## 2. Modelo de dados

```mermaid
erDiagram
  USER ||--o{ SERVICE_ORDER : "created_by"
  USER ||--o{ WORKFLOW_EVENT : "actor_id"
  USER |o--o{ AUDIT_LOG : "actor_id (opcional)"
  CONTRACT ||--o{ SERVICE_ORDER : "contract_id"
  SERVICE_ORDER ||--o{ WORKFLOW_EVENT : "order_id"

  USER {
    int id PK
    string username UK
    string email UK
    string password_hash
    string role
    bool active
  }
  CONTRACT {
    int id PK
    string number UK
    string supplier
    text object
    decimal total_value
    date start_date
    date end_date
  }
  SERVICE_ORDER {
    int id PK
    string number UK
    int contract_id FK
    string kind "OS ou OFB"
    text description
    decimal value
    string status
    date due_date
    int created_by FK
  }
  WORKFLOW_EVENT {
    int id PK
    int order_id FK
    string action
    string from_status
    string to_status
    text notes
    int actor_id FK
  }
  AUDIT_LOG {
    int id PK
    int actor_id FK
    string action
    string entity
    int entity_id
    text detail
    string ip
  }
```

## 3. Fluxo da OS/OFB (base para o BPMN)

Estados e transições extraídos da tabela `TRANSITIONS` de `app.py`. O ciclo de correção é o laço `avaliacao_qualidade` / `avaliacao_aderencia` → `demanda_correcao` → `recebimento_provisorio`.

```mermaid
stateDiagram-v2
  [*] --> emitida: gestor/admin emite
  emitida --> recebimento_provisorio: entregar (contratada)
  recebimento_provisorio --> avaliacao_qualidade: receber_provisorio (fiscal técnico)
  avaliacao_qualidade --> avaliacao_aderencia: conforme (fiscal técnico/requisitante)
  avaliacao_qualidade --> demanda_correcao: nao_conforme
  avaliacao_aderencia --> recebimento_definitivo: aderente (fiscal administrativo)
  avaliacao_aderencia --> demanda_correcao: nao_aderente
  demanda_correcao --> recebimento_provisorio: corrigido (contratada)
  recebimento_definitivo --> glosa_sancao: receber_definitivo (fiscal técnico/requisitante)
  glosa_sancao --> faturamento: verificar (gestor/fiscal adm.)
  faturamento --> nota_fiscal: autorizar (gestor)
  nota_fiscal --> regularidades: emitir_nf (contratada)
  regularidades --> liquidacao: regular (fiscal adm.)
  regularidades --> regularidades: irregular (pendência)
  liquidacao --> paga: pagar (fiscal adm.)
  paga --> [*]
```

O perfil `admin` pode executar todas as transições.

## 4. Casos de uso por perfil (UML — diagrama de casos de uso)

| Caso de uso | admin | gestor_contrato | fiscal_tecnico | fiscal_requisitante | fiscal_administrativo | contratada |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| Entrar / sair / trocar senha | x | x | x | x | x | x |
| Consultar contratos, OS/OFB, painel e relatórios | x | x | x | x | x | x |
| Cadastrar e editar contrato | x | x | | | | |
| Emitir OS/OFB | x | x | | | | |
| Entregar objeto e registrar correção | x | | | | | x |
| Receber provisoriamente | x | | x | | | |
| Avaliar qualidade (conforme / não conforme) | x | | x | x | | |
| Avaliar aderência | x | | | | x | |
| Recebimento definitivo | x | | x | x | | |
| Verificar glosa/sanção | x | x | | | x | |
| Autorizar faturamento | x | x | | | | |
| Registrar nota fiscal | x | | | | | x |
| Comprovar regularidades e registrar pagamento | x | | | | x | |
| Consultar trilha de auditoria | x | x | | | | |
| Verificar saúde da aplicação (`/health`, sem login) | x | x | x | x | x | x |

## 5. Protótipo

Os protótipos de tela são as próprias páginas Jinja2 em `templates/` (`login`, `dashboard`, `contracts`, `orders`, `order_detail`, `form`, `reports`, `audit`). Para a rubrica, capture as telas rodando o roteiro do README e salve em `docs/projeto/telas/`.
