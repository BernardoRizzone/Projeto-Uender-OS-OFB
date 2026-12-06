# ADR-002 — Workflow e autorização por tabela de transições no servidor

**Status:** Aceita (retroativa) · **Data da decisão:** 24/08/2026 (commit `db89d6b`) · **Registro:** 02/12/2026
**Proprietário:** Bernardo Rizzone Sousa Vale de Araujo

## Contexto
Uma OS/OFB percorre 12 estados, do `emitida` ao `paga`, com laço de correção e participação de seis perfis. É preciso garantir que só o perfil certo execute cada etapa, que a evidência seja obrigatória e que cada mudança deixe rastro.

Alternativas:
1. **Tabela declarativa `TRANSITIONS` (estado → ações, destino, perfis)**, validada no servidor (escolhida).
2. `if/else` espalhado em cada rota.
3. Biblioteca de máquina de estados.
4. Esconder botões nos templates e confiar no front-end.

## Decisão
O dicionário `TRANSITIONS` em `app.py` é a única fonte da verdade do fluxo. A rota `/orders/<id>/transition` monta as ações permitidas a partir do estado atual e do perfil, recusa ação fora da lista (`abort(403)` ou formulário inválido) e exige texto de evidência (mínimo de 5 caracteres, em `TransitionForm`). Cada transição grava um `WorkflowEvent` e um `AuditLog`. O perfil `admin` está em todas as transições.

## Consequências
**Positivas**
- Mudar o fluxo (por exemplo, o ciclo de correção) é editar dados, não lógica.
- Autorização no servidor: esconder o botão não é a única defesa.
- Auditoria completa: quem, quando, de qual estado para qual, com evidência.

**Negativas e riscos**
- Qualquer edição da tabela pode quebrar o fluxo sem aviso se não houver teste (risco R6 do A07). Hoje não há teste das transições.
- `admin` em todas as etapas enfraquece a separação de funções; aceitável na demonstração, não em produção.
- A tabela está no mesmo arquivo das rotas (ver ADR-001, consequência negativa).

## Conformidade
- Toda mudança em `TRANSITIONS` exige teste que percorra o caminho afetado (Ficha 3, requisitos RF-08 e RF-09).
- Nenhuma rota altera `ServiceOrder.status` fora da função `transition`.

## Justificativa (autor e obra)
SOMMERVILLE (2018), cap. 4 — Engenharia de requisitos (requisitos de segurança e de processo viram regras verificáveis) e cap. 6 — Projeto de arquitetura (segurança como requisito não funcional que molda a arquitetura).

## Como verificar
Testes automatizados: (a) OS não conforme vai a `demanda_correcao` e só volta a `recebimento_provisorio` pela contratada; (b) perfil indevido não consegue a transição. Estão previstos em `tests/test_workflow.py` (item M do backlog).

## Changelog
- 0.1 (02/12/2026, Bernardo): versão inicial.
- Nota de 06/12/2026 (Bernardo): a consequência "Hoje não há teste das transições" foi resolvida por `tests/test_workflow.py` (PR #5). O texto acima foi mantido porque ADR aceita é imutável (AWS, 2022).
