# Caderno de Dinâmicas — Fichas 1 a 10 (OS_OFB_CEUB)

| Identificação | Preenchimento |
| :--- | :--- |
| **Curso** | Ciência da Computação, Turma B 2026/2 — CEUB |
| **Disciplina** | Engenharia de Software — Prof. Uender Amaral |
| **Projeto integrador** | OS/OFB `OS_OFB_CEUB` — Opção A (evolução do OS/OFB) |
| **Aluno** | Bernardo Rizzone Sousa Vale de Araujo (individual) |
| **Repositório** | https://github.com/BernardoRizzone/Projeto-Uender-OS-OFB |
| **Data** | 02/12/2026 |

**Como ler este caderno.** Toda resposta aponta uma evidência no repositório (arquivo, commit, PR, teste). Onde a evidência ainda não existe, está escrito "ainda não existe" e há uma ação. O estado do repositório considerado é o de 04/12/2026: `master` com a release `v1.0.0`, PRs #1, #4, #5, #6, #7, #11, #12 e #13, 17 testes pytest com cobertura de 90% no pipeline (`testes.yml`, mínimo 70%), quadro Kanban no GitHub Projects e issues de defeitos registradas.

Referências: SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson, 2018. PRESSMAN, Roger S.; MAXIM, Bruce R. *Engenharia de software: uma abordagem profissional*. 9. ed. Porto Alegre: AMGH, 2021. Capítulos indicativos; confira o sumário do seu exemplar.

---

## Ficha 1 — A jornada completa do Ciclo 1

| Unidade | Conceito-chave | Evidência no projeto | Ponto a reforçar |
| :--- | :--- | :--- | :--- |
| **U1 Visão geral** | Atributos de qualidade (Sommerville, cap. 1): segurança, manutenibilidade, auditabilidade | `README.md`, seção "Segurança demonstrada": hash de senha, CSRF, RBAC no servidor, CSP; tabela `AuditLog` em `models.py` | Declarar por escrito qual atributo o sistema promete (auditabilidade e segurança) e como se mede |
| **U2 Modelos de processo** | Processo dirigido por plano, ágil ou híbrido (Sommerville, cap. 2 e 3) | Fluxo de negócio em `TRANSITIONS` (`app.py`); processo de desenvolvimento por branch + PR (`feature/trocar-senha`, PR #1 e #4) | BPMN do fluxo no Bizagi (base pronta em `docs/projeto/modelagem.md`, seção 3); justificar o modelo híbrido no plano (`docs/gestao/plano-simplificado.md`) |
| **U3 Requisitos** | Requisitos funcionais e não funcionais; MoSCoW (Sommerville, cap. 4) | Roteiro de demonstração em 7 passos no `README.md`; validações em `forms.py`; matriz de rastreabilidade (Ficha 3) | Requisitos, histórias com critérios de aceitação e MoSCoW em `docs/projeto/requisitos.md`; backlog priorizado na Ficha 7; quadro Kanban no GitHub Projects (https://github.com/users/BernardoRizzone/projects/1); BPMN e UML em `docs/projeto/diagramas/` (mapa no Miro opcional) |
| **U4 Projeto do sistema** | Arquitetura em camadas e modelo de dados (Sommerville, cap. 5 e 6) | `app.py`, `models.py` (5 entidades), `forms.py`, `config.py`, `templates/`; `docs/projeto/modelagem.md`; ADR-001 e ADR-002 | UML e protótipo no Miro; regra de negócio ainda dentro de `app.py` |
| **U5 Implementação** | Ambiente reproduzível e versionamento (Sommerville, cap. 7 e 25) | `requirements.txt` com versões fixas; instruções PowerShell e WSL no README; commits `db89d6b`, `1f5545b`, `eca18e0`; PR #1 e #4 | Sem `.gitignore` (há `.pyc`, `.db` e `.coverage` no Git); commits grandes; falta `.env.example` |
| **U6 Teste do sistema** | Teste de desenvolvimento e de release (Sommerville, cap. 8) | 9 testes em `tests/` (`test_app.py` 3, `test_regras.py` 1, `test_rotas.py` 5); `.github/workflows/testes.yml` | Cobertura de 70% está no README, não no pipeline; workflow e autorização sem teste |
| **U7 Sustentação** | Gerenciamento de configuração, release e registro de decisões (Sommerville, cap. 9 e 25; AWS, 2022, sobre ADR) | `docs/adr/` (ADR-001 a 004), `docs/release/plano-de-release.md`, `docs/release/handover.md`; release `v1.0.0` publicada no GitHub; teste de retomada em clone limpo feito pelo autor em 04/12/2026 (5 min 38 s, 17 testes verdes) | Teste de retomada por uma terceira pessoa (não realizado, sem colega disponível); aceite do patrocinador (A11) |

* **Principal evolução técnica no Ciclo 1:** sair de um sistema que só roda na minha máquina para um com autenticação, RBAC, auditoria, troca de senha por PR e testes automatizados rodando no GitHub Actions.
* **Evidência mais forte que consigo demonstrar hoje:** PR #1 → PR #4: funcionalidade nova (`/change-password`) entrando por branch, com teste e pipeline.
* **Maior lacuna a ser tratada no Ciclo 2:** o núcleo do sistema, o workflow da OS/OFB com seus perfis, não tem nenhum teste.

---

## Ficha 2 — Radar de domínio técnico

Escala: 0 = não consigo explicar; 1 = explico com ajuda; 2 = aplico no projeto; 3 = aplico e justifico citando autor e evidência.

> **Proposta baseada nas evidências do repositório.** Esta ficha é autoavaliação: ajuste cada linha ao que você consegue explicar em voz alta na arguição. Nível 3 só vale se você citar autor, capítulo e evidência sem consultar.

| Dimensão | 0 | 1 | 2 | 3 | Evidência ou ação de melhoria |
| :--- | :-: | :-: | :-: | :-: | :--- |
| **Método e processo** | [ ] | [x] | [ ] | [ ] | Fluxo OS/OFB implementado; BPMN em `docs/projeto/diagramas/fluxo-os-ofb.bpmn` (imagem `.png`) |
| **Requisitos e rastreabilidade** | [ ] | [x] | [ ] | [ ] | Matriz da Ficha 3 criada agora; falta backlog MoSCoW e histórias |
| **Projeto e arquitetura** | [ ] | [ ] | [x] | [ ] | `models.py` e camadas; ADR-001/002 escritas; subir para 3 ao defender com Sommerville cap. 6 |
| **Implementação e Git** | [ ] | [ ] | [x] | [ ] | Branch + PR usados; falta `.gitignore`, commits menores |
| **Qualidade e testes** | [ ] | [ ] | [x] | [ ] | 9 testes verdes (confirmar no Actions); falta justificar a estratégia com Sommerville cap. 8 |
| **Ambiente e integração contínua** | [ ] | [ ] | [x] | [ ] | `testes.yml` em push e PR; falta cobertura e proteção de branch |

* **Competência mais consolidada e a prova disso:** implementação e Git, provada pelo PR #1 mesclado e pelo workflow em `.github/workflows/testes.yml`.
* **Competência prioritária para a próxima iteração:** requisitos e rastreabilidade (testes do workflow).
* **Ação concreta, responsável e prazo:** escrever `tests/test_workflow.py` cobrindo o ciclo de correção e os perfis; Bernardo; até 10/12/2026 (atividade C do cronograma, A04).

---

## Ficha 3 — Matriz de rastreabilidade requisito-teste

| ID | História ou regra | Código relacionado | Teste automatizado | Resultado / evidência |
| :--- | :--- | :--- | :--- | :--- |
| **RF-01** | A senha do usuário nunca é armazenada em texto puro | `models.py` → `User.set_password` | `test_regras.py::test_senha_nao_fica_em_texto_puro` | A confirmar na última execução do Actions |
| **RF-02** | Páginas internas exigem login | `app.py` → `@login_required` | `test_rotas.py::test_contracts_exige_login`; `test_app.py::test_protected_redirect` | A confirmar no Actions |
| **RF-03** | Usuário válido entra e vê o painel | `app.py` → `login_view`, `dashboard` | `test_rotas.py::test_login_valido_abre_painel`; `test_app.py::test_login_and_dashboard` | A confirmar no Actions |
| **RF-04** | Troca de senha exige a senha atual correta | `app.py` → `change_password`; `forms.py` → `ChangePasswordForm` | `test_rotas.py::test_trocar_senha_com_senha_atual_errada` | Só o caminho de erro está coberto |
| **RF-05** | Relatório de OS/OFB exportável em CSV | `app.py` → `report_csv` | `test_rotas.py::test_exportar_relatorio_csv` | A confirmar no Actions |
| **RF-06** | Usuário consegue sair do sistema | `app.py` → `logout` | `test_rotas.py::test_logout_redireciona_corretamente` | Teste fraco: verifica só o status 200 |
| **RF-07** | Tela de login identifica o sistema | `templates/login.html` | `test_app.py::test_login_page` | A confirmar no Actions |
| **RF-08** | OS não conforme entra em demanda de correção e só volta ao recebimento provisório por entrega da contratada | `app.py` → `TRANSITIONS`, `transition` | **Nenhum** (previsto em `tests/test_workflow.py`) | Lacuna |
| **RF-09** | Cada etapa só pode ser executada pelo perfil autorizado | `app.py` → `roles`, `transition` | **Nenhum** (previsto em `tests/test_workflow.py`) | Lacuna |

* **Requisito crítico ainda sem teste:** RF-08 e RF-09 (workflow e autorização); também sem teste: limite de 5 tentativas de login (HTTP 429), trilha de auditoria e validação de data final posterior à inicial no contrato.
* **Teste que não aponta requisito identificado:** `test_login_page` verifica apenas texto de tela; o teste de logout não prova que a sessão foi encerrada.
* **Correção de rastreabilidade a ser realizada e responsável:** criar `tests/test_workflow.py` (RF-08, RF-09), completar RF-04 com o caminho feliz e fortalecer RF-06; Bernardo; atividade C do A04.

---

## Ficha 4 — Clínica de sustentação

| Critério | Atende | Parcial | Não atende | Evidência ou lacuna |
| :--- | :-: | :-: | :-: | :--- |
| **Clonar e executar sem apoio oral** | [ ] | [x] | [ ] | README tem venv, `pip install` e `python app.py`; não descreve `DATABASE_URL`; banco versionado traz estado antigo |
| **Arquitetura e decisões documentadas** | [ ] | [x] | [ ] | ADR-001 a 004 em `docs/adr/` e `docs/projeto/modelagem.md` (com BPMN, UML e telas), mesclados na `master` |
| **Suíte automatizada verde** | [ ] | [x] | [ ] | 9 testes; última execução não verificada por mim; sem teste do workflow |
| **Pipeline executado a cada push** | [x] | [ ] | [ ] | `testes.yml` em push e PR para `main`/`master` |
| **Configuração separada do código** | [ ] | [x] | [ ] | `config.py` lê variáveis de ambiente, mas `SECRET_KEY` tem valor padrão e as senhas de seed estão em `app.py`; não há `.env.example` |
| **Release identificável e rastreável** | [ ] | [ ] | [x] | Nenhuma tag nem release no repositório |
| **Log e verificação de saúde** | [ ] | [x] | [ ] | `AuditLog` registra ações de negócio e a rota `/health` verifica aplicação e banco (RF-16, `tests/test_health.py`); ainda não há log de aplicação |
| **Plano de manutenção e handover** | [ ] | [x] | [ ] | `docs/release/handover.md`; testado pelo autor em clone limpo (04/12/2026, 5 min 38 s); teste por terceiro não realizado |

* **Risco de sustentação mais crítico:** não existir release rastreável, com banco e artefatos gerados misturados ao código, de modo que outra pessoa não reproduz o estado entregue.
* **Menor ação capaz de reduzir esse risco:** `.gitignore`, retirar `os_ofb.db`, `.pyc` e `.coverage` do Git, criar `.env.example` e publicar a tag `v1.0.0`.
* **Como a equipe provará a melhoria:** clonar o repositório em pasta limpa, seguir só o README, rodar `pytest` e anotar o resultado no `handover.md`.

---

## Ficha 5 — Leitura orientada por decisão

* **Autor:** Ian Sommerville.
* **Obra, edição, editora e ano:** *Engenharia de software*, 10. ed., São Paulo: Pearson, 2018.
* **Capítulo ou seção consultada:** cap. 8, Teste de software (testes de desenvolvimento e teste de release, baseado em requisitos); confira a numeração das seções no seu exemplar.
* **Conceito identificado:** testar a partir dos requisitos, de modo que cada requisito tenha ao menos um teste que o exercite, em vez de testar o que é fácil de testar.
* **Conceito com minhas palavras:** um teste só vale se protege algo que o usuário pediu. Cobertura alta com testes que não ligam a nenhum requisito dá falsa segurança.
* **Decisão do projeto relacionada:** escrever `tests/test_workflow.py` guiado pela matriz da Ficha 3 (RF-08 e RF-09), antes de perseguir percentual de cobertura.
* **Alternativa considerada e motivo do descarte:** aumentar a cobertura com testes de rotas simples (status 200). Descartada porque sobe o número sem proteger o ciclo de correção, que é o requisito crítico.
* **Critério usado para escolher:** risco (R6 no A07) e impacto no usuário: um erro no workflow impede o pagamento da OS.
* **Evidência esperada após a decisão:** matriz da Ficha 3 sem requisito crítico sem teste e pipeline verde com o novo arquivo de testes.

---

## Ficha 6 — Registro de decisão de arquitetura (ADR)

Texto completo em [`docs/adr/ADR-002-workflow-e-rbac-por-tabela-de-transicoes.md`](../adr/ADR-002-workflow-e-rbac-por-tabela-de-transicoes.md). Resumo:

* **Título da decisão (ADR):** ADR-002 — Workflow e autorização por tabela de transições no servidor.
* **Status:** [ ] proposta | [x] aceita (retroativa, autor) | [ ] substituída
* **Contexto e problema:** 12 estados, 6 perfis, laço de correção, evidência obrigatória e trilha de auditoria.
* **Decisão tomada:** dicionário `TRANSITIONS` em `app.py` como fonte única; validação no servidor; evento de workflow e auditoria a cada transição.
* **Alternativas analisadas:** `if/else` por rota; biblioteca de máquina de estados; esconder botões no front-end.
* **Justificativa com autor, obra e capítulo:** Sommerville (2018), cap. 4 (requisitos de segurança verificáveis) e cap. 6 (arquitetura e requisitos não funcionais).
* **Consequências positivas:** mudar o fluxo é editar dados; autorização não depende do front-end; auditoria completa.
* **Riscos e consequências negativas:** sem teste, qualquer edição da tabela pode quebrar o fluxo; `admin` em todas as etapas; tabela dentro de `app.py`.
* **Como a decisão será verificada na prática:** testes RF-08 e RF-09 no pipeline.

---

## Ficha 7 — Escopo da evolução no Ciclo 2

| # | Mudança ou evolução | Prioridade (M/S/C/W) | Critério de aceitação | Teste ou evidência |
| :--- | :--- | :-: | :--- | :--- |
| **ex.** | *Encerrar OS registrando data e responsável* | *M* | *OS encerrada não aceita novo lançamento* | *teste de transição de estado inválida* |
| **1** | Testar o ciclo de correção (`nao_conforme` → `demanda_correcao` → `corrigido`) | M | OS não conforme só volta a `recebimento_provisorio` por ação da contratada | `tests/test_workflow.py` verde no pipeline |
| **2** | Testar autorização por perfil nas transições e rotas restritas | M | Perfil indevido não altera status (403 ou formulário inválido) | `tests/test_workflow.py` |
| **3** | Medir cobertura no pipeline com mínimo de 70% (ADR-004) | M | Pipeline falha abaixo do limite | Execução do Actions com tabela de cobertura |
| **4** | Release v1.0.0 com notas de versão | M | Tag publicada com suíte verde | Tag e GitHub Release |
| **5** | `.gitignore`, `.env.example` e retirar artefatos gerados do Git | S | Clone limpo sobe só com o README | Teste de retomada (handover) |
| **6** | Rota `/health` (evolução leve do Ciclo 2; log de aplicação fica para depois) | C | Responde 200 com JSON de status e 503 se o banco falhar | `tests/test_health.py` verde no pipeline |
| **7** | Cálculo automático de glosa/sanção | W | Fora desta entrega | — |

* **Recorte da Iteração 1:** documentação de jornada e planejamento (kit A01–A12, fichas, ADRs, modelagem).
* **Funcionalidades explicitamente fora do escopo:** cálculo automático de glosa/sanção, nota fiscal real, integração com ERP, deploy em produção com TLS e banco gerenciado.
* **Risco técnico principal:** os testes de workflow dependerem de estado compartilhado do banco; mitigação: banco temporário nos testes (`DATABASE_URL` definido em `tests/conftest.py`).
* **Definição de pronto da evolução:** suíte verde no pipeline, cobertura ≥ 70% medida, requisitos críticos com teste, PR revisado com checklist, documentação atualizada e issue fechada.

---

## Ficha 8 — Prontidão para release

| Elemento | Definição atual | Responsável | Evidência ou local |
| :--- | :--- | :--- | :--- |
| **EXEMPLO — Versão e tag** | *v1.0.0 marcada no Git após a suíte verde* | *líder técnico da equipe* | *tag publicada no repositório* |
| **Ambiente de publicação** | Execução local a partir do clone (`python app.py`, servidor de desenvolvimento do Flask); não há deploy em nuvem | Bernardo | README |
| **Versão e tag da release** | `v1.0.0` (publicada na aba Releases do GitHub) | Bernardo | Aba Releases do GitHub |
| **Configurações e segredos** | `SECRET_KEY`, `DATABASE_URL`, `COOKIE_SECURE` por variável de ambiente; senhas de demonstração no seed | Bernardo | `config.py`, `.env.example` |
| **Banco e dados iniciais** | `seed()` cria tabelas, 6 usuários e o contrato CT-001/2026 se o banco estiver vazio | Bernardo | `app.py` |
| **Pipeline de implantação** | Não existe; só CI de testes (fora do escopo) | Bernardo | `.github/workflows/testes.yml` |
| **Log e verificação de saúde** | `AuditLog` (negócio); rota `/health` (item 6 da Ficha 7) | Bernardo | `models.py`, `app.py` |
| **Rollback e recuperação** | `git checkout v<anterior>` e restaurar a cópia do arquivo `.db` | Bernardo | `docs/release/plano-de-release.md` |

* **Riscos conhecidos:** `SECRET_KEY` padrão; senhas de seed publicadas; SQLite sem concorrência; versão de Python do pipeline (3.10) diferente da local.
* **Roteiro mínimo para publicar o sistema:** ver [`docs/release/plano-de-release.md`](../release/plano-de-release.md).
* **Critério para declarar a release disponível:** tag publicada, suíte e cobertura verdes no Actions, README testado em clone limpo.

---

## Ficha 9 — Acordo de equipe e plano de iterações

### Responsabilidades da equipe

| Integrante | Responsabilidade principal | Responsabilidade de apoio | Evidência de contribuição |
| :--- | :--- | :--- | :--- |
| Bernardo Rizzone Sousa Vale de Araujo | Gerência, desenvolvimento, testes e documentação (projeto individual) | Papéis GP, Dev e QA da matriz RACI (A06) | Commits e PRs do repositório; Kit A01–A12; docs/ |

### Marcos e iterações

| Marco | Objetivo da apresentação | Entrega mínima | Data pactuada |
| :--- | :--- | :--- | :--- |
| **Iteração 1** | Jornada e planejamento (critérios 1, 2, 3 e 6) | Problema, processo, requisitos, projeto; TAP, EAP, cronograma e riscos | A pactuar com a turma |
| **Iteração 2** | Construção e qualidade (critérios 4, 5 e 6) | Sistema funcionando, testes no pipeline, Kanban em uso | A pactuar com a turma |
| **Iteração 3** | Entrega e sustentação (critérios 6 e 7) | Release, handover, indicadores, lições aprendidas | A pactuar com a turma |

> Os objetivos acima seguem a apresentação do projeto integrador (rubrica v3). O caderno da Aula 8 descreve as iterações de modo ligeiramente diferente; confirme com o professor qual versão vale.

* **Ritual de acompanhamento da equipe:** ao fim de cada sessão de trabalho, atualizar o quadro Kanban e uma linha de status; toda semana, atualizar o A09 e a revisão de riscos (A07) a cada 2 a 3 semanas (Sommerville, cap. 23).
* **Como as decisões serão registradas:** ADR em `docs/adr/`, mudanças de escopo no A10 e issue no GitHub.
* **Como atrasos e riscos serão tratados:** o prazo não se estende, o escopo se reduz (itens C e W caem primeiro); riscos altos do A07 têm dono, ação e indicador.

---

## Ficha 10 — Checklist de entrega

- [x] Jornada do Ciclo 1 reconstruída com evidências localizáveis. *(Ficha 1)*
- [x] Radar de domínio técnico preenchido. *(Ficha 2 é proposta; confirme com sua honestidade)*
- [ ] Requisitos críticos conectados aos testes que os protegem. *(matriz criada; RF-08 e RF-09 ainda sem teste)*
- [x] Lacunas de sustentação identificadas e priorizadas. *(Ficha 4)*
- [x] Leitura orientada vinculada a uma decisão real do projeto. *(Ficha 5)*
- [x] ADR redigida, com alternativa descartada e justificativa. *(Ficha 6 e `docs/adr/`)*
- [x] Escopo da evolução priorizado por MoSCoW e limitado. *(Ficha 7)*
- [x] Plano inicial de release preenchido, com responsáveis. *(Ficha 8)*
- [x] Responsabilidades e marcos pactuados pela equipe. *(Ficha 9; datas a pactuar)*
- [ ] Repositório atualizado e aplicação executando sem erro. *(commit dos arquivos desta entrega pendente; testar em clone limpo)*
- [ ] Suíte automatizada verde e pipeline verificável. *(confirmar a última execução no Actions)*
- [x] Próxima ação, responsável e prazo definidos.

**Critério de encerramento:** compreender o estado atual (Fichas 1 e 4), escolher um incremento coerente (Ficha 7) e saber qual evidência produzir, citando o autor (Fichas 5 e 6).

* **Próxima ação da equipe:** versionar `docs/`, `.gitignore`, `.env.example`, workflow com cobertura e `tests/test_workflow.py` em um PR; confirmar pipeline verde; criar a tag `v1.0.0`.
* **Responsável:** Bernardo.
* **Prazo:** conforme A04 (repositório pronto até 07/12/2026; defesa em 14/12/2026 às 08h).
* **Link do repositório:** https://github.com/BernardoRizzone/Projeto-Uender-OS-OFB

---

## Apoio: banco de perguntas para arguição

As respostas estão em [`docs/defesa/roteiro-de-defesa.md`](../defesa/roteiro-de-defesa.md).
