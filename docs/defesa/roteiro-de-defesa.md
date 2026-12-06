# Roteiro de defesa — OS_OFB_CEUB

Cada apresentação dura 15 a 20 minutos, com arguição individual. Responda sempre com **evidência** (arquivo, PR, teste) e **autor, obra e capítulo**. Não afirme nada que não consiga mostrar no repositório. Capítulos de Sommerville (2018) são indicativos; confira o sumário do seu exemplar.

## Pitch de 3 minutos
1. **Problema:** fiscais de contrato não veem num só lugar o estado de cada OS/OFB antes de atestar e autorizar o faturamento.
2. **Solução:** o OS/OFB conduz cada ordem por 12 estados, com perfis, evidência obrigatória, ciclo de correção e trilha de auditoria (`app.py`, `TRANSITIONS`).
3. **Como construí:** Flask + SQLAlchemy + SQLite em camadas (ADR-001); toda mudança por branch e PR (PR #1 a #15); pytest no GitHub Actions com cobertura mínima de 70% (ADR-003 e ADR-004); BPMN, UML e mapa de requisitos em `docs/projeto/`.
4. **Como gerenciei:** plano híbrido, A01–A12 no Kit, caminho crítico A → C → E → F (8 dias), riscos com dono e situação (A07), valor agregado (A09) e quadro Kanban no GitHub Projects.
5. **O que entreguei, o que falta e o que aprendi:** testes do workflow, cobertura de 90% no pipeline, `/health` e release `v1.0.0` entregues (Ficha 7); faltam retomada por terceiro e `SECRET_KEY` obrigatória (issue #9); lições no A12.

## Mapa critério → onde está a evidência
| # | Critério | Evidência |
| :--- | :--- | :--- |
| 1 | Jornada evidenciada | Fichas 1 e 3 |
| 2 | Processo e requisitos | BPMN em `docs/projeto/diagramas/`, `docs/projeto/requisitos.md` (histórias e MoSCoW), mapa de requisitos, Ficha 7, Kanban |
| 3 | Projeto do sistema | `docs/projeto/modelagem.md` (arquitetura, dados, UML de classes e casos de uso, 10 telas), `models.py`, ADR-001 e 002 |
| 4 | Ambiente, implementação e versionamento | Histórico Git, PR #1 a #15, `requirements.txt`, README, teste em clone limpo (`handover.md`) |
| 5 | Qualidade e testes | `tests/` (17 testes), `testes.yml` (cobertura 90%), ADR-004, matriz da Ficha 3, issues de defeitos |
| 6 | Gerenciamento | Kit A01–A12, `plano-simplificado.md`, quadro Kanban |
| 7 | Sustentação e encerramento | `plano-de-release.md`, `handover.md`, ADRs, A12 |
| 8 | Apresentação e defesa | Este roteiro e Fichas 5 e 6 |

## As 12 perguntas de arguição

**1. Qual requisito este teste protege?**
Exemplo: `test_senha_nao_fica_em_texto_puro` protege RF-01 (senha nunca em texto puro), implementado em `User.set_password` com hash do Werkzeug. A matriz completa está na Ficha 3. Autor: Sommerville, cap. 4 (rastreabilidade) e cap. 8.

**2. Qual decisão de arquitetura é a mais difícil de reverter e por quê?**
O modelo de dados e o workflow como tabela (`models.py`, `TRANSITIONS`): dados de produção dependem de nomes de estado e colunas. O banco em si é fácil de trocar pela `DATABASE_URL`, porque o ORM isola o SQL (ADR-001). Sommerville, cap. 6.

**3. Que evidência mostra que a aplicação está operável agora?**
README testado em clone limpo, `python app.py` sobe em `127.0.0.1:5000`, a rota `/health` responde `ok` (RF-16), login com os usuários de demonstração e o roteiro de 7 passos; Actions verde. Feito em 04/12/2026: clone limpo em 5 min 38 s, 17 testes verdes, `/health` ok (`handover.md`). Repita na véspera.

**4. O que acontece se a implantação falhar no meio do processo?**
Não há deploy automatizado: a aplicação roda do clone. Se a atualização falhar, volto ao código da tag anterior (`git checkout v<anterior>`) e restauro o `os_ofb.db.bak` copiado antes (plano de release, seção Rollback). Risco registrado como R1 (contingência: clone ensaiado e vídeo reserva). Sommerville, cap. 25.

**5. Qual mudança pode quebrar comportamento já entregue?**
Qualquer edição de `TRANSITIONS`, que muda o fluxo de todas as OS/OFB; e mudança em `models.py` sem migração. Mitigação: testes do ciclo de correção e de perfis antes de editar (R6, Ficha 7 itens 1 e 2). Sommerville, cap. 9 (evolução).

**6. Como outra equipe descobre as configurações necessárias?**
README e `.env.example`: `SECRET_KEY`, `DATABASE_URL` e `COOKIE_SECURE`; valores padrão estão em `config.py`. Sommerville, cap. 25.4 (lançamento inclui arquivos de configuração e documentação).

**7. Que débito técnico foi assumido conscientemente?**
(a) Regra de negócio em `app.py` junto das rotas (ADR-001); (b) SQLite e servidor de desenvolvimento; (c) `admin` em todas as transições (ADR-002); (d) limite de tentativas de login em memória; (e) senhas de demonstração no seed. Cada um está listado em ADR ou no handover.

**8. Qual autor e capítulo sustentam a escolha realizada?**
Arquitetura em camadas: Sommerville, cap. 6. Testes por requisito: Sommerville, cap. 8 (Ficha 5). Configuração, CI e lançamentos: Sommerville, cap. 25. Plano híbrido: Sommerville, cap. 23 (23.2 e 23.4). Riscos: cap. 22 (22.1).

**9. Que risco tem maior impacto na próxima iteração?**
R1 (o sistema não subir na demonstração) e R6 (regressão no workflow), ambos com exposição 6 no A07. Para R1, ensaio em clone limpo uma semana antes e vídeo reserva. Sommerville, 22.1 (evitar, minimizar, contingência).

**10. O que está explicitamente fora do escopo desta entrega?**
Cálculo automático de glosa/sanção, nota fiscal real e integração com ERP, deploy em produção com TLS e banco gerenciado, aplicativo móvel (A01 e Ficha 7, itens W).

**11. Como se comprova que a evolução não introduziu regressão?**
Pelo pipeline: a suíte roda em cada push e PR, com cobertura mínima de 70% (ADR-003 e ADR-004), mais os testes de workflow. Sommerville, cap. 24.4 ("nunca quebre a construção") e cap. 8.

**12. Que documentação permite retomar o projeto sem apoio oral?**
README, `docs/release/handover.md` (mapa do repositório, como subir, como testar, onde mexer, dívidas), `docs/adr/`, `docs/projeto/modelagem.md` e o Kit de gestão.

## Perguntas prováveis além das 12
- **"Qual foi a evolução do OS/OFB?"** Troca de senha pelo usuário (PR #1, `/change-password`, RF-04) e a verificação de saúde `/health` (RF-16, `tests/test_health.py`), ambas por branch e pull request com o pipeline verde; mais a prova do ciclo de correção e da autorização por perfil com testes (RF-08 e RF-09). Fundamentação: Sommerville, cap. 9 (evolução de software).
- **"O README dizia 70% de cobertura antes de haver medição no pipeline. Por quê?"** A medição era local. O ADR-004 e o PR #5 colocaram `--cov-fail-under=70` no workflow; hoje o pipeline mede 90%. Lição registrada no A12.
- **"Por que o banco e os `.pyc` estavam no Git?"** Faltava `.gitignore` desde o commit inicial; corrigido no PR #5 (atividade A, commit `ac0881a`) e registrado como lição no A12.
- **"Seu projeto é individual: como entende o RACI?"** Papéis acumulados (GP, Dev, QA); a matriz mostra qual papel responde (A) por cada entrega.
- **"Qual a diferença entre marco e entregável?"** Marco é ponto de revisão; entregável é produto entregue ao cliente (Sommerville, 23.3).
- **"Como calculou o caminho crítico?"** Somando durações dos caminhos da rede em A04: A → C → E → F = 2 + 4 + 1 + 1 = 8 dias, o mais longo (A → D → E → F = 7; A → B → E → F = 6).
- **"O que dizem seus indicadores (A09)?"** Em 04/12, todo o trabalho de A a E estava pronto: VA = 37 h contra VP = 6 h da linha de base (IDP > 1, adiantado) e custo real de 12 h (IDC ≈ 3,1, abaixo do custo). A estimativa ficou pessimista, cerca de 3x acima do real, dentro da faixa do cone da incerteza (Sommerville, Fig. 23.9); a lição está no A12.
