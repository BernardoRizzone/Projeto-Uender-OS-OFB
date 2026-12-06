# Requisitos do OS/OFB — histórias de usuário, critérios de aceitação e MoSCoW

Levantados a partir do comportamento do código em 02/12/2026 e atualizados em 06/12/2026 (`app.py`, `forms.py`, `models.py`) e do roteiro de demonstração do README. Os IDs RF-01 a RF-09 são os mesmos da matriz de rastreabilidade (Ficha 3). A coluna Prioridade é a do **Ciclo 2** para o que ainda falta provar: o que já está implementado é "M" porque sustenta o MVP.

Referência: SOMMERVILLE (2018), cap. 4 — Engenharia de requisitos (requisitos funcionais e não funcionais, gestão e priorização). O mapa visual está em [`diagramas/mapa-requisitos.png`](diagramas/mapa-requisitos.png) (agrupado por tema, com MoSCoW e situação dos testes); a imagem pode ser colocada em um quadro do Miro.

![Mapa de requisitos](diagramas/mapa-requisitos.png)

## Requisitos funcionais

| ID | História de usuário | Critério de aceitação | Prior. | Teste | Estado |
| :--- | :--- | :--- | :-: | :--- | :--- |
| RF-01 | Como usuário, quero que minha senha seja guardada com hash, para que ninguém a leia no banco | `password_hash` difere da senha e `check_password` valida | M | `test_regras.py` | Implementado e testado |
| RF-02 | Como usuário, quero que páginas internas exijam login, para proteger os dados | Rota interna sem sessão redireciona para `/login` | M | `test_rotas.py`, `test_app.py` | Implementado e testado |
| RF-03 | Como usuário, quero entrar com minhas credenciais e ver o painel | Credencial válida abre o painel; inválida mostra erro e conta tentativa; 5 falhas em 5 min geram HTTP 429 | M | `test_rotas.py`, `test_app.py` (429 sem teste) | Implementado; parcial |
| RF-04 | Como usuário, quero trocar minha senha informando a atual, para manter minha conta segura | Senha atual errada é recusada; senha nova com mínimo de 6 caracteres e confirmação igual é aceita e auditada | M | `test_rotas.py`; `test_workflow.py` (caminho feliz) | Implementado e testado |
| RF-05 | Como gestor, quero exportar as OS/OFB em CSV, para análise externa | Arquivo CSV com cabeçalho e uma linha por OS, ação auditada | S | `test_rotas.py` | Implementado e testado |
| RF-06 | Como usuário, quero sair do sistema | Logout (POST) encerra a sessão e volta ao login | S | `test_rotas.py` (fraco) | Implementado; teste a fortalecer |
| RF-07 | Como usuário, quero identificar o sistema na tela de login | Título "Acesso ao OS/OFB" visível | C | `test_app.py` | Implementado e testado |
| RF-08 | Como fiscal, quero devolver uma OS não conforme para correção, para que a contratada a refaça | `nao_conforme` leva a `demanda_correcao`; só a contratada (ou admin) registra `corrigido`, que volta a `recebimento_provisorio` | M | `test_workflow.py` | Implementado e testado |
| RF-09 | Como gestor, quero que cada etapa só seja feita pelo perfil autorizado, para separar funções | Perfil indevido não altera o status; rotas restritas devolvem 403 | M | `test_workflow.py` | Implementado e testado |
| RF-10 | Como gestor, quero cadastrar e editar contratos | Número único; data final posterior à inicial; ação auditada | M | — | Implementado; sem teste |
| RF-11 | Como gestor, quero emitir OS/OFB vinculada a um contrato | OS nasce em `emitida` com evento de workflow; exige contrato cadastrado | M | `test_workflow.py` (emissão) | Implementado e testado (pelo ciclo de correção) |
| RF-12 | Como fiscal, quero que cada etapa exija evidência | Observação com ao menos 5 caracteres; sem ela a etapa não é registrada | M | `test_workflow.py` | Implementado e testado |
| RF-13 | Como gestor, quero consultar a trilha de auditoria | Admin e gestor veem as últimas 200 ações com autor, entidade e IP | S | — | Implementado; sem teste |
| RF-14 | Como usuário, quero pesquisar OS por número, descrição ou status | Filtro devolve só as OS que casam com o termo e o status | S | — | Implementado; sem teste |
| RF-15 | Como usuário, quero um painel com OS por status e valor total | Contagem por status e soma coerentes com a base | C | — | Implementado; sem teste |
| RF-16 | Como operador, quero verificar se a aplicação está saudável | `/health`, sem login, responde 200 com `{"status":"ok","database":"ok"}`; se o banco falhar, responde 503 | C | `test_health.py` | Implementado e testado (evolução do Ciclo 2) |
| RF-17 | Como gestor, quero que a glosa/sanção seja calculada automaticamente | — | W | — | Fora do escopo desta entrega |

## Requisitos não funcionais

| ID | Requisito | Critério de aceitação | Prior. | Evidência |
| :--- | :--- | :--- | :-: | :--- |
| RNF-01 | Segurança | Hash de senha, CSRF, sessão HttpOnly/SameSite, CSP, RBAC no servidor | M | README, `config.py`, `app.py` |
| RNF-02 | Auditabilidade | Toda ação de negócio gera `AuditLog` e `WorkflowEvent` | M | `models.py`, `app.py` |
| RNF-03 | Reprodutibilidade do ambiente | Clone limpo sobe só com o README em até 10 minutos | M | `handover.md` (clone limpo em 5 min 38 s, 04/12/2026) |
| RNF-04 | Qualidade verificável | Suíte no pipeline com cobertura mínima de 70% | M | ADR-004; `testes.yml` (90% no pipeline) |
| RNF-05 | Manutenibilidade | Decisões estruturais registradas em ADR; fluxo em tabela única | S | `docs/adr/` |
| RNF-06 | Configuração fora do código | `SECRET_KEY`, `DATABASE_URL` e `COOKIE_SECURE` por variável de ambiente | S | `config.py`, `.env.example` |

## Resumo MoSCoW
- **M (obrigatório):** RF-01 a 04, 08 a 12; RNF-01 a 04.
- **S (importante):** RF-05, 06, 13, 14; RNF-05 e 06.
- **C (desejável):** RF-07, 15, 16.
- **W (fora desta entrega):** RF-17 (glosa/sanção automática), nota fiscal real, ERP, deploy em produção.
