# ADR-001 — Monolito Flask em camadas com SQLite

**Status:** Aceita (retroativa) · **Data da decisão:** 24/08/2026 (commit `db89d6b`) · **Registro:** 02/12/2026
**Proprietário:** Bernardo Rizzone Sousa Vale de Araujo

## Contexto
O OS/OFB precisa de autenticação, autorização por perfil, CRUD de contratos e OS/OFB, workflow com trilha de auditoria e relatórios. O projeto é individual, acadêmico, e deve rodar em qualquer máquina de laboratório sem servidor de banco. O tempo disponível é o semestre 2026/2.

Alternativas consideradas:
1. **Monolito Flask com SQLAlchemy + SQLite** (escolhida).
2. Monolito com PostgreSQL.
3. API separada (Flask/FastAPI) + front-end SPA.

## Decisão
Usamos um monolito Flask organizado em camadas: apresentação (`templates/`, `static/`), rotas e regras de workflow (`app.py`), validação de entrada (`forms.py`, WTForms com CSRF), persistência (`models.py`, SQLAlchemy) e configuração por variáveis de ambiente (`config.py`). O banco é SQLite (`os_ofb.db`); a URL pode ser trocada por `DATABASE_URL`.

## Consequências
**Positivas**
- Instalação em três comandos (venv, `pip install`, `python app.py`); nada além de Python.
- O ORM isola o SQL; trocar o banco exige mudar `DATABASE_URL`, não as rotas.
- Superfície pequena para testar e para outra pessoa assumir (handover).

**Negativas e riscos**
- SQLite limita concorrência e não serve para produção multiusuário.
- Regras de negócio (a tabela `TRANSITIONS` e as checagens de perfil) vivem em `app.py`, junto das rotas. A separação em camadas é parcial: débito técnico assumido. Evolução prevista: extrair um módulo `services.py`.
- O banco `os_ofb.db` está versionado no Git, o que mistura dados e código (tratado em ADR-004 e no plano de release).

## Conformidade
- Acesso a dados somente via modelos SQLAlchemy; sem SQL concatenado.
- Configuração sensível (`SECRET_KEY`, `DATABASE_URL`, `COOKIE_SECURE`) lida de variáveis de ambiente.
- Nova regra de negócio entra no PR com teste (ver ADR-003).

## Justificativa (autor e obra)
SOMMERVILLE (2018), cap. 6 — Projeto de arquitetura: a arquitetura em camadas separa responsabilidades e permite substituir uma camada sem reescrever as demais; a escolha afeta desempenho, segurança, disponibilidade e manutenibilidade. PRESSMAN e MAXIM (2021), parte de modelagem — conceitos de projeto e arquitetura.

## Como verificar
Trocar `DATABASE_URL` para outro banco SQLAlchemy sem alterar `templates/`; revisar se os modelos são os únicos pontos que tocam o banco.

## Changelog
- 0.1 (02/12/2026, Bernardo): versão inicial.
