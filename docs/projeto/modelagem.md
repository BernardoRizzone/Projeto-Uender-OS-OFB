# Modelagem do OS/OFB — arquitetura, dados e fluxo

> Derivada diretamente do código (`app.py`, `models.py`, `forms.py`, `config.py`). Se o código mudar, este arquivo deve mudar no mesmo PR (ver ADR-003).
> Os diagramas desta página estão em Mermaid (o GitHub renderiza). Os diagramas formais BPMN e UML estão em `docs/projeto/diagramas/` (seção 6) e foram derivados do mesmo código.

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

Os protótipos de tela são as próprias páginas Jinja2 em `templates/` (`login`, `dashboard`, `contracts`, `orders`, `order_detail`, `form`, `reports`, `audit`). As capturas abaixo foram feitas com o sistema rodando localmente (dados de demonstração) e estão em `docs/projeto/telas/`.

| Tela | Captura | Perfil |
| :--- | :--- | :--- |
| Login | ![Login](telas/01-login.png) | sem sessão |
| Painel de execução | ![Painel](telas/02-painel.png) | admin |
| Contratos | ![Contratos](telas/03-contratos.png) | gestor do contrato |
| Emitir OS/OFB | ![Emitir OS/OFB](telas/04-nova-os.png) | gestor do contrato |
| Lista de OS/OFB | ![Lista de OS/OFB](telas/05-lista-os.png) | gestor do contrato |
| Detalhe da OS/OFB com trilha do processo (3 etapas) | ![Detalhe da OS](telas/06-detalhe-os.png) | fiscal técnico |
| RBAC: perfil sem ação no estado atual | ![Sem ação disponível](telas/07-sem-acao-rbac.png) | contratada |
| Relatórios | ![Relatórios](telas/08-relatorios.png) | gestor do contrato |
| Trilha de auditoria | ![Auditoria](telas/09-auditoria.png) | admin |
| Trocar senha | ![Trocar senha](telas/10-trocar-senha.png) | fiscal técnico |

## 6. Diagramas formais (BPMN e UML)

| Diagrama | Arquivo | Origem no código |
| :--- | :--- | :--- |
| BPMN 2.0 — fluxo da OS/OFB com raias por perfil | [`diagramas/fluxo-os-ofb.png`](diagramas/fluxo-os-ofb.png) (imagem) e [`diagramas/fluxo-os-ofb.bpmn`](diagramas/fluxo-os-ofb.bpmn) (editável no bpmn.io ou Bizagi) | tabela `TRANSITIONS` de `app.py` |
| Mapa de requisitos (RF/RNF por tema, MoSCoW e testes) | [`diagramas/mapa-requisitos.png`](diagramas/mapa-requisitos.png) | [`requisitos.md`](requisitos.md) |
| UML — diagrama de classes | [`diagramas/classes.png`](diagramas/classes.png) | `models.py` |
| UML — diagrama de casos de uso | [`diagramas/casos-de-uso.png`](diagramas/casos-de-uso.png) | seção 4 e decoradores `@roles` de `app.py` |

![Fluxo BPMN da OS/OFB](diagramas/fluxo-os-ofb.png)

![Diagrama de classes](diagramas/classes.png)

![Casos de uso](diagramas/casos-de-uso.png)
