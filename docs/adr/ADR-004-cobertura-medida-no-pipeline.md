# ADR-004 — Cobertura medida no pipeline com mínimo de 70%

**Status:** Aceita · **Data:** 02/12/2026 · **Aceita em:** 02/12/2026 (PR #5 mesclado)
**Proprietário:** Bernardo Rizzone Sousa Vale de Araujo

## Contexto
O README declara 70% de cobertura para `app.py`, e o repositório contém um arquivo `.coverage` versionado. Porém `pytest-cov` não está em `requirements.txt` e o workflow só executa `python -m pytest`. Logo, o número existe, mas não é reproduzível por outra pessoa nem verificado a cada push. A rubrica (critério 5) pede cobertura medida no pipeline.

Alternativas: manter só o número no README; medir localmente sem falhar o build; medir no pipeline com limite mínimo (escolhida).

## Decisão
Adicionamos `pytest-cov` ao `requirements.txt` e alteramos o passo de testes para
`python -m pytest --cov=app --cov=models --cov=forms --cov=config --cov-report=term-missing --cov-fail-under=70`.
O pipeline falha se a cobertura ficar abaixo de 70%. O arquivo `.coverage` sai do Git (`.gitignore`).

## Consequências
**Positivas:** a métrica passa a ser reproduzível e verificável por qualquer pessoa; regressão de cobertura quebra o build.
**Negativas e riscos:** cobertura mede linhas executadas, não qualidade dos testes (por isso a matriz de rastreabilidade, Ficha 3, é complementar); o limite pode atrasar um PR; o valor real combinado de `app.py`, `models.py`, `forms.py` e `config.py` ainda precisa ser medido uma vez.

## Conformidade
PR que reduza a cobertura abaixo do limite não é mesclado.

## Justificativa (autor e obra)
SOMMERVILLE (2018), cap. 8 — Teste de software, e cap. 24 — Gerenciamento da qualidade (medição e controle de qualidade).

## Como verificar
Execução verde no Actions mostrando a tabela de cobertura; teste de falha forçando o limite acima do real.

## Changelog
- 0.1 (02/12/2026, Bernardo): proposta. Passa a **Aceita** após merge do PR que altera o workflow.
- 1.0 (02/12/2026, Bernardo): **Aceita** com o merge do PR #5; `testes.yml` usa `--cov-fail-under=70` e o pipeline mede 90%.
