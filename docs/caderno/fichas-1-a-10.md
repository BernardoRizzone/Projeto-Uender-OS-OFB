# Caderno de Dinâmicas — Fichas 1 a 10 (OS_OFB_CEUB)

| Identificação | Preenchimento |
| :--- | :--- |
| **Curso** | Ciência da Computação, Turma B 2026/2 — CEUB |
| **Disciplina** | Engenharia de Software — Prof. Uender Amaral |
| **Projeto integrador** | OS/OFB `OS_OFB_CEUB` — Opção A (evolução do OS/OFB) |
| **Aluno** | Bernardo Rizzone Sousa Vale de Araujo (individual) |
| **Repositório** | https://github.com/BernardoRizzone/Projeto-Uender-OS-OFB |
| **Data** | 02/12/2026 (diagnóstico) · atualizado em 06/12/2026 |

**Como ler este caderno.** Toda resposta aponta uma evidência no repositório (arquivo, commit, PR, teste). As Fichas 1 a 4 guardam o **diagnóstico feito em 02/12/2026**, no início do Ciclo 2, e mostram ao lado o **que foi feito até 06/12/2026**: é assim que a jornada fica rastreável, do problema encontrado à evidência que o resolve. Estado do repositório em 06/12/2026: `master` com a release `v1.0.0`, PRs #1, #4 a #7 e #11 a #15 mesclados, 17 testes pytest com cobertura de 90% no pipeline (`testes.yml`, mínimo 70%), quadro Kanban no GitHub Projects e 5 defeitos registrados como issues (#2, #3, #8 e #10 fechadas; #9 aberta como débito).

Referências: SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson, 2018. PRESSMAN, Roger S.; MAXIM, Bruce R. *Engenharia de software: uma abordagem profissional*. 9. ed. Porto Alegre: AMGH, 2021. Capítulos indicativos; confira o sumário do seu exemplar.

---

## Ficha 1 — A jornada completa do Ciclo 1

| Unidade | Conceito-chave | Evidência no projeto | Ponto a reforçar (diagnóstico de 02/12) | Situação em 06/12/2026 |
| :--- | :--- | :--- | :--- | :--- |
| **U1 Visão geral** | Atributos de qualidade (Sommerville, cap. 1): segurança, manutenibilidade, auditabilidade | `README.md`, seção "Segurança demonstrada": hash de senha, CSRF, RBAC no servidor, CSP; tabela `AuditLog` em `models.py` | Declarar por escrito qual atributo o sistema promete (auditabilidade e segurança) e como se mede | Atributos prometidos declarados nos RNF-01 (segurança) e RNF-02 (auditabilidade) de `docs/projeto/requisitos.md` |
| **U2 Modelos de processo** | Processo dirigido por plano, ágil ou híbrido (Sommerville, cap. 2 e 3) | Fluxo de negócio em `TRANSITIONS` (`app.py`); processo de desenvolvimento por branch + PR (`feature/trocar-senha`, PR #1 e #4) | BPMN do fluxo no Bizagi (base pronta em `docs/projeto/modelagem.md`, seção 3); justificar o modelo híbrido no plano (`docs/gestao/plano-simplificado.md`) | Feito: BPMN em `docs/projeto/diagramas/fluxo-os-ofb.bpmn` (PR #12); abordagem híbrida justificada em `docs/gestao/plano-simplificado.md` |
| **U3 Requisitos** | Requisitos funcionais e não funcionais; MoSCoW (Sommerville, cap. 4) | Roteiro de demonstração em 7 passos no `README.md`; validações em `forms.py`; matriz de rastreabilidade (Ficha 3) | Requisitos, histórias com critérios de aceitação e MoSCoW em `docs/projeto/requisitos.md`; backlog priorizado na Ficha 7; quadro Kanban no GitHub Projects (https://github.com/users/BernardoRizzone/projects/1); BPMN e UML em `docs/projeto/diagramas/` (mapa no Miro opcional) | Feito: 17 RF e 6 RNF com MoSCoW em `requisitos.md`, mapa em `diagramas/mapa-requisitos.png` (PR #14), backlog na Ficha 7 e quadro no GitHub Projects |
| **U4 Projeto do sistema** | Arquitetura em camadas e modelo de dados (Sommerville, cap. 5 e 6) | `app.py`, `models.py` (5 entidades), `forms.py`, `config.py`, `templates/`; `docs/projeto/modelagem.md`; ADR-001 e ADR-002 | UML e protótipo no Miro; regra de negócio ainda dentro de `app.py` | Feito: UML de classes e de casos de uso e 10 telas em `docs/projeto/` (PR #12); regra em `app.py` segue como débito aceito (ADR-001) |
| **U5 Implementação** | Ambiente reproduzível e versionamento (Sommerville, cap. 7 e 25) | `requirements.txt` com versões fixas; instruções PowerShell e WSL no README; commits `db89d6b`, `1f5545b`, `eca18e0`; PR #1 e #4 | Sem `.gitignore` (há `.pyc`, `.db` e `.coverage` no Git); commits grandes; falta `.env.example` | Feito: `.gitignore`, `.env.example` e artefatos gerados fora do Git (PR #5); commits pequenos por tipo (`feat`, `test`, `docs`) a partir do PR #5 |
| **U6 Teste do sistema** | Teste de desenvolvimento e de release (Sommerville, cap. 8) | 9 testes em `tests/` (`test_app.py` 3, `test_regras.py` 1, `test_rotas.py` 5); `.github/workflows/testes.yml` | Cobertura de 70% está no README, não no pipeline; workflow e autorização sem teste | Feito: 17 testes, `tests/test_workflow.py` cobre ciclo de correção e perfis; cobertura de 90% medida no pipeline com mínimo de 70% (PR #5, ADR-004) |
| **U7 Sustentação** | Gerenciamento de configuração, release e registro de decisões (Sommerville, cap. 9 e 25; AWS, 2022, sobre ADR) | `docs/adr/` (ADR-001 a 004), `docs/release/plano-de-release.md`, `docs/release/handover.md`; release `v1.0.0` publicada no GitHub; teste de retomada em clone limpo feito pelo autor em 04/12/2026 (5 min 38 s, 17 testes verdes) | Teste de retomada por uma terceira pessoa (não realizado, sem colega disponível); aceite do patrocinador (A11) | Release, ADRs, handover e retomada em clone limpo concluídos; pendentes só a retomada por terceiro e o aceite (A11) |

* **Principal evolução técnica no Ciclo 1:** sair de um sistema que só roda na minha máquina para um com autenticação, RBAC, auditoria, troca de senha por PR e testes automatizados rodando no GitHub Actions.
* **Evidência mais forte que consigo demonstrar hoje:** PR #1 → PR #4: funcionalidade nova (`/change-password`) entrando por branch, com teste e pipeline.
* **Maior lacuna a ser tratada no Ciclo 2:** o núcleo do sistema, o workflow da OS/OFB com seus perfis, não tinha nenhum teste. **Tratada:** `tests/test_workflow.py` (6 testes, PR #5) cobre o ciclo de correção, a autorização por perfil e a evidência obrigatória.

---

## Ficha 2 — Radar de domínio técnico

Escala: 0 = não consigo explicar; 1 = explico com ajuda; 2 = aplico no projeto; 3 = aplico e justifico citando autor e evidência.

> **Proposta baseada nas evidências do repositório.** Esta ficha é autoavaliação: ajuste cada linha ao que você consegue explicar em voz alta na arguição. Nível 3 só vale se você citar autor, capítulo e evidência sem consultar.

| Dimensão | 0 | 1 | 2 | 3 | Evidência ou ação de melhoria |
| :--- | :-: | :-: | :-: | :-: | :--- |
| **Método e processo** | [ ] | [ ] | [x] | [ ] | BPMN do fluxo em `docs/projeto/diagramas/fluxo-os-ofb.bpmn`; abordagem híbrida justificada (Sommerville, 23.2) no plano simplificado |
| **Requisitos e rastreabilidade** | [ ] | [ ] | [x] | [ ] | Histórias, critérios de aceitação e MoSCoW em `requisitos.md`; mapa de requisitos; matriz da Ficha 3 com testes por requisito |
| **Projeto e arquitetura** | [ ] | [ ] | [x] | [ ] | `models.py` e camadas; ADR-001 e 002; UML de classes e casos de uso; subir para 3 ao defender com Sommerville cap. 6 |
| **Implementação e Git** | [ ] | [ ] | [x] | [ ] | 15 PRs por branch; `.gitignore` e `.env.example`; commits por tipo a partir do PR #5 |
| **Qualidade e testes** | [ ] | [ ] | [x] | [ ] | 17 testes verdes no Actions, cobertura de 90%; estratégia por requisito justificada com Sommerville cap. 8 (Ficha 5) |
| **Ambiente e integração contínua** | [ ] | [ ] | [x] | [ ] | `testes.yml` em push e PR com `--cov-fail-under=70`; clone limpo sobe em 5 min 38 s; falta proteção de branch |

> Diagnóstico de 02/12/2026: método e processo e requisitos estavam no nível 1 (sem BPMN, sem backlog MoSCoW). Nível 3 é atribuído na arguição, ao citar autor e evidência sem consultar.

* **Competência mais consolidada e a prova disso:** implementação e Git, provada pelo PR #1 mesclado e pelo workflow em `.github/workflows/testes.yml`.
* **Competência prioritária para a próxima iteração:** requisitos e rastreabilidade (testes do workflow). **Feito no PR #5.**
* **Ação concreta, responsável e prazo:** escrever `tests/test_workflow.py` cobrindo o ciclo de correção e os perfis; Bernardo; até 10/12/2026 (atividade C do cronograma, A04). **Concluída em 02/12/2026 (PR #5).**

---

## Ficha 3 — Matriz de rastreabilidade requisito-teste

| ID | História ou regra | Código relacionado | Teste automatizado | Resultado / evidência |
| :--- | :--- | :--- | :--- | :--- |
| **RF-01** | A senha do usuário nunca é armazenada em texto puro | `models.py` → `User.set_password` | `test_regras.py::test_senha_nao_fica_em_texto_puro` | Verde no pipeline |
| **RF-02** | Páginas internas exigem login | `app.py` → `@login_required` | `test_rotas.py::test_contracts_exige_login`; `test_app.py::test_protected_redirect` | Verde no pipeline |
| **RF-03** | Usuário válido entra e vê o painel | `app.py` → `login_view`, `dashboard` | `test_rotas.py::test_login_valido_abre_painel`; `test_app.py::test_login_and_dashboard` | Verde no pipeline (limite de 5 tentativas, HTTP 429, sem teste) |
| **RF-04** | Troca de senha exige a senha atual correta | `app.py` → `change_password`; `forms.py` → `ChangePasswordForm` | `test_rotas.py::test_trocar_senha_com_senha_atual_errada`; `test_workflow.py::test_trocar_senha_com_sucesso` | Verde; caminho de erro e caminho feliz cobertos |
| **RF-05** | Relatório de OS/OFB exportável em CSV | `app.py` → `report_csv` | `test_rotas.py::test_exportar_relatorio_csv` | Verde no pipeline |
| **RF-06** | Usuário consegue sair do sistema | `app.py` → `logout` | `test_rotas.py::test_logout_redireciona_corretamente` | Verde, mas teste fraco: verifica só o status 200 |
| **RF-07** | Tela de login identifica o sistema | `templates/login.html` | `test_app.py::test_login_page` | Verde no pipeline |
| **RF-08** | OS não conforme entra em demanda de correção e só volta ao recebimento provisório por entrega da contratada | `app.py` → `TRANSITIONS`, `transition` | `test_workflow.py::test_ciclo_de_correcao_completo`; `test_workflow.py::test_fiscal_nao_executa_a_correcao_da_contratada` | Verde (PR #5) |
| **RF-09** | Cada etapa só pode ser executada pelo perfil autorizado | `app.py` → `roles`, `transition` | `test_workflow.py::test_acao_fora_do_estado_atual_e_recusada`; `test_workflow.py::test_contratada_nao_cadastra_contrato_nem_ve_auditoria` | Verde (PR #5) |
| **RF-12** | Cada etapa exige evidência | `app.py` → `transition`; `forms.py` | `test_workflow.py::test_transicao_exige_evidencia` | Verde (PR #5) |
| **RF-16** | `/health` informa se aplicação e banco estão no ar | `app.py` → `health` | `test_health.py::test_health_responde_ok_sem_login`; `test_health.py::test_health_devolve_503_se_o_banco_falhar` | Verde (PR #6) |

* **Requisito crítico ainda sem teste:** nenhum dos críticos (M) do fluxo. Diagnóstico de 02/12: RF-08 e RF-09 não tinham teste; resolvido no PR #5. Seguem sem teste, por prioridade menor: limite de 5 tentativas de login (HTTP 429), trilha de auditoria (RF-13), validação de datas do contrato (RF-10), pesquisa (RF-14) e painel (RF-15).
* **Teste que não aponta requisito identificado:** `test_login_page` verifica apenas texto de tela (RF-07, prioridade C); o teste de logout não prova que a sessão foi encerrada.
* **Correção de rastreabilidade realizada e responsável:** `tests/test_workflow.py` criado (RF-08, RF-09, RF-12) e caminho feliz do RF-04 coberto, Bernardo, PR #5. Pendente: fortalecer RF-06 e testar o HTTP 429 (RF-03).

---

## Ficha 4 — Clínica de sustentação

| Critério | Atende | Parcial | Não atende | Evidência ou lacuna |
| :--- | :-: | :-: | :-: | :--- |
| **Clonar e executar sem apoio oral** | [x] | [ ] | [ ] | README com venv, instalação, variáveis e demonstração; `.env.example`; banco fora do Git; clone limpo subiu em 5 min 38 s (`handover.md`). *Em 02/12: parcial.* |
| **Arquitetura e decisões documentadas** | [x] | [ ] | [ ] | ADR-001 a 004 em `docs/adr/`; `docs/projeto/modelagem.md` com BPMN, UML e telas. *Em 02/12: parcial.* |
| **Suíte automatizada verde** | [x] | [ ] | [ ] | 17 testes verdes no Actions, incluindo o workflow. *Em 02/12: parcial (9 testes, sem workflow).* |
| **Pipeline executado a cada push** | [x] | [ ] | [ ] | `testes.yml` em push e PR para `main`/`master`, com cobertura mínima de 70% |
| **Configuração separada do código** | [ ] | [x] | [ ] | `config.py` lê variáveis de ambiente e há `.env.example`; segue o `SECRET_KEY` padrão e as senhas de seed em `app.py` (débito registrado na issue #9) |
| **Release identificável e rastreável** | [x] | [ ] | [ ] | Tag e GitHub Release `v1.0.0` na `master`, com notas de versão. *Em 02/12: não atendia.* |
| **Log e verificação de saúde** | [ ] | [x] | [ ] | `AuditLog` registra ações de negócio e a rota `/health` verifica aplicação e banco (RF-16, `tests/test_health.py`); não há log de aplicação |
| **Plano de manutenção e handover** | [ ] | [x] | [ ] | `docs/release/handover.md`; testado pelo autor em clone limpo (04/12/2026, 5 min 38 s); teste por terceiro não realizado |

* **Risco de sustentação mais crítico (diagnóstico de 02/12):** não existir release rastreável, com banco e artefatos gerados misturados ao código, de modo que outra pessoa não reproduz o estado entregue. **Tratado** no PR #5 e na release `v1.0.0`. Risco atual mais crítico: `SECRET_KEY` padrão (issue #9).
* **Menor ação capaz de reduzir esse risco:** `.gitignore`, retirar `os_ofb.db`, `.pyc` e `.coverage` do Git, criar `.env.example` e publicar a tag `v1.0.0`. **Feito.** Para o risco atual: exigir `SECRET_KEY` por variável de ambiente fora da demonstração.
* **Como a equipe provou a melhoria:** clone em pasta limpa seguindo só o README, `pytest` com 17 testes verdes e `/health` ok, registrado no `handover.md` em 04/12/2026.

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
* **Evidência obtida:** `tests/test_workflow.py` mesclado no PR #5; RF-08, RF-09 e RF-12 com teste verde; cobertura chegou a 90% como consequência, não como meta.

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
* **Riscos e consequências negativas:** sem teste, qualquer edição da tabela pode quebrar o fluxo (mitigado no PR #5); `admin` em todas as etapas; tabela dentro de `app.py`.
* **Como a decisão será verificada na prática:** testes RF-08 e RF-09 no pipeline. **Verificada:** `tests/test_workflow.py` verde no Actions desde o PR #5.

---

## Ficha 7 — Escopo da evolução no Ciclo 2

| # | Mudança ou evolução | Prioridade (M/S/C/W) | Critério de aceitação | Teste ou evidência |
| :--- | :--- | :-: | :--- | :--- |
| **ex.** | *Encerrar OS registrando data e responsável* | *M* | *OS encerrada não aceita novo lançamento* | *teste de transição de estado inválida* |
| **1** | Testar o ciclo de correção (`nao_conforme` → `demanda_correcao` → `corrigido`) | M | OS não conforme só volta a `recebimento_provisorio` por ação da contratada | `tests/test_workflow.py` verde no pipeline. **Feito (PR #5)** |
| **2** | Testar autorização por perfil nas transições e rotas restritas | M | Perfil indevido não altera status (403 ou formulário inválido) | `tests/test_workflow.py`. **Feito (PR #5)** |
| **3** | Medir cobertura no pipeline com mínimo de 70% (ADR-004) | M | Pipeline falha abaixo do limite | Execução do Actions com tabela de cobertura. **Feito (PR #5, 90%)** |
| **4** | Release v1.0.0 com notas de versão | M | Tag publicada com suíte verde | Tag e GitHub Release. **Feito (`v1.0.0`)** |
| **5** | `.gitignore`, `.env.example` e retirar artefatos gerados do Git | S | Clone limpo sobe só com o README | Teste de retomada (handover). **Feito (PR #5; retomada em 04/12)** |
| **6** | Rota `/health` (evolução leve do Ciclo 2; log de aplicação fica para depois) | C | Responde 200 com JSON de status e 503 se o banco falhar | `tests/test_health.py` verde no pipeline. **Feito (PR #6)** |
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
- [x] Radar de domínio técnico preenchido com honestidade. *(Ficha 2; nível 3 só na arguição)*
- [x] Requisitos críticos conectados aos testes que os protegem. *(Ficha 3; `tests/test_workflow.py`, PR #5)*
- [x] Lacunas de sustentação identificadas e priorizadas. *(Ficha 4)*
- [x] Leitura orientada vinculada a uma decisão real do projeto. *(Ficha 5)*
- [x] ADR redigida, com alternativa descartada e justificativa. *(Ficha 6 e `docs/adr/`)*
- [x] Escopo da evolução priorizado por MoSCoW e limitado. *(Ficha 7)*
- [x] Plano inicial de release preenchido, com responsáveis. *(Ficha 8)*
- [x] Responsabilidades e marcos pactuados pela equipe. *(Ficha 9; datas das iterações não divulgadas pelo professor)*
- [x] Repositório atualizado e aplicação executando sem erro. *(clone limpo em 04/12/2026: 5 min 38 s, `/health` ok)*
- [x] Suíte automatizada verde e pipeline verificável. *(17 testes no Actions, cobertura de 90%)*
- [x] Próxima ação, responsável e prazo definidos.

**Critério de encerramento:** compreender o estado atual (Fichas 1 e 4), escolher um incremento coerente (Ficha 7) e saber qual evidência produzir, citando o autor (Fichas 5 e 6).

* **Próxima ação da equipe:** ensaiar a defesa (roteiro em `docs/defesa/`), gravar um vídeo reserva da demonstração (contingência do R1) e pedir o aceite do patrocinador (A11). Ações anteriores (PR com testes e cobertura, tag `v1.0.0`) concluídas.
* **Responsável:** Bernardo.
* **Prazo:** conforme A04 (repositório pronto até 07/12/2026; defesa em 14/12/2026 às 08h).
* **Link do repositório:** https://github.com/BernardoRizzone/Projeto-Uender-OS-OFB

---

## Apoio: banco de perguntas para arguição

As respostas estão em [`docs/defesa/roteiro-de-defesa.md`](../defesa/roteiro-de-defesa.md).
