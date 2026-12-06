# Plano Simplificado de Gerenciamento do Projeto (10 peças)

Entregável da Aula 10. Os artefatos detalhados estão em [`Kit_Artefatos_OS_OFB_Bernardo.xlsx`](Kit_Artefatos_OS_OFB_Bernardo.xlsx).

| # | Peça | Onde está | Resumo |
| :--- | :--- | :--- | :--- |
| 1 | Objetivo e valor | A01_TAP | Release v1.0.0 com suíte verde, cobertura medida e handover; valor: fiscais acompanham cada OS/OFB em um só lugar |
| 2 | Partes interessadas | A02 | Professor, fiscal técnico, gestor do contrato, contratada, banca |
| 3 | Escopo e EAP | A03 | 5 pacotes: Gestão, Implantação, Evolução, Qualidade, Sustentação |
| 4 | Critérios de aceitação | A03 e A11 | Cada pacote da EAP tem critério verificável |
| 5 | Cronograma e marcos | A04 | Caminho crítico A → C → E → F, 8 dias úteis |
| 6 | Responsáveis (RACI) | A06 | Projeto individual: papéis GP, Dev e QA; um A por entrega |
| 7 | Quadro Kanban em uso | Aba Kanban; GitHub Projects (https://github.com/users/BernardoRizzone/projects/1) | WIP ≤ 2; atualizar a cada sessão |
| 8 | Riscos com estratégia | A07 | 6 riscos, 4 de nível alto, cada um com dono, indicador e situação atualizada em 06/12/2026 |
| 9 | Indicadores | A09 | Valor agregado (VP, VA, CR, IDP e IDC) por semana; S1 apurada em 04/12/2026 |
| 10 | Ferramenta justificada | Abaixo | Trello/GitHub Projects + Kit XLSX |

## Abordagem: híbrida
Marcos e governança fixos (3 iterações e defesa, calendário da disciplina) com conteúdo que evolui por backlog e Kanban. Justificativa: Sommerville (2018), 23.2, defende "uma mistura sensata" de plano e agilidade; o PMBOK 8 trata a adaptação do ciclo ao contexto. Regra ágil adotada: o prazo não se estende, o escopo se reduz (Sommerville, 23.4).

## Ferramentas
- **GitHub Projects (ou Trello):** o quadro deve ficar ligado às issues e PRs do repositório, o que dá coerência entre quadro e código (critério 6). Se usar Trello, copiar o mesmo conteúdo da aba Kanban do Kit.
- **Kit XLSX:** cronograma com caminho crítico, PERT, riscos e EVM com fórmulas.
- **BPMN/UML:** `docs/projeto/diagramas/` (BPMN editável em `.bpmn`, imagens e UML), derivados de `app.py` e `models.py`.

## Estimativa e contingência
PERT por atividade (A05) com 30% de contingência (Sommerville, p. 640). Total pontual de referência: 12 dias úteis; o cronograma de 8 dias de caminho crítico em A04 usa a duração mais provável por atividade e deve ser revisto a cada 2 a 3 semanas.

## Premissas desta versão
As horas planejadas (A09), as durações e as estimativas O/M/P (A05) formam a linha de base de 02/12/2026. O A04 compara essa linha de base com o realizado (atividades A a E concluídas em 02 e 03/12, antes do prazo). Repositório pronto até 07/12/2026 e defesa em 14/12/2026 às 08h; as datas das Iterações 1, 2 e 3 não foram divulgadas pelo professor.
