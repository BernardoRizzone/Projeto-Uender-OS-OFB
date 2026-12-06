# ADR-003 — Feature branches, pull requests e integração contínua com pytest

**Status:** Aceita (retroativa) · **Data da decisão:** 24/08/2026 (PR #1) e 30/09/2026 (PR #4) · **Registro:** 02/12/2026
**Proprietário:** Bernardo Rizzone Sousa Vale de Araujo

## Contexto
Projeto individual no GitHub. É preciso evidência rastreável de cada mudança e uma forma barata de detectar regressão. Alternativas: commit direto em `master`; GitFlow completo (`develop`, `release/*`, `hotfix/*`); GitHub Flow (`master` estável + branches curtas + PR).

## Decisão
Usamos GitHub Flow: `master` é a linha principal; cada mudança nasce em `feature/<nome>` (exemplo: `feature/trocar-senha`) e entra por pull request. O workflow `.github/workflows/testes.yml` roda `python -m pytest` em push e pull request para `main`/`master`, com Python 3.10 num runner Ubuntu.

## Consequências
**Positivas**
- Cada mudança fica com PR, mensagem e histórico (`PR #1` troca de senha, `PR #4` testes e Actions).
- A suíte roda fora da máquina do autor, o que ajuda a encontrar o "funciona na minha máquina".
- Mais simples que GitFlow para uma pessoa só (o guia da AWS reconhece a sobrecarga do GitFlow).

**Negativas e riscos**
- Sem revisor, o PR vira autoaprovação; compensar com checklist de PR e issues.
- A branch `master` não está protegida e não exige pipeline verde para mesclar.
- O pipeline roda em Python 3.10; o desenvolvimento local usa outra versão (os `.pyc` do repositório são de 3.14). Risco de divergência.
- Hoje o pipeline não mede cobertura (ver ADR-004).

## Conformidade
- Nenhum commit direto em `master`; mudanças por PR com descrição e referência à issue.
- Mensagens de commit no formato `tipo: descrição` (`feat`, `test`, `docs`, `ci`, `fix`).
- Ativar proteção de `master` exigindo o check "Testes Automatizados" (configuração no GitHub, ação do autor).

## Justificativa (autor e obra)
SOMMERVILLE (2018), cap. 25 — Gerenciamento de configuração (versões, construção do sistema, integração contínua, gerenciamento de mudanças e lançamentos); cap. 24.4 — verificar antes do check-in e nunca quebrar a construção. AWS (2022): ADR registra o porquê e prefere a opção com menos sobrecarga para o contexto.

## Como verificar
Aba Actions do GitHub com execução verde a cada PR; lista de PRs fechados; proteção de branch ativa.

## Changelog
- 0.1 (02/12/2026, Bernardo): versão inicial.
- Nota de 06/12/2026 (Bernardo): a consequência "Hoje o pipeline não mede cobertura" foi resolvida pelo ADR-004 (PR #5). O texto acima foi mantido porque ADR aceita é imutável (AWS, 2022).
