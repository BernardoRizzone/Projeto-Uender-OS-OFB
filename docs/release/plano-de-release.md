# Plano de release — OS_OFB_CEUB v1.0.0

Base: Ficha 8 (Caderno de Dinâmicas) e Sommerville (2018), cap. 25 — Gerenciamento de configuração (25.4, lançamentos) e cap. 9 — Evolução de software.

## Estado atual (06/12/2026)
Release `v1.0.0` publicada (tag e GitHub Release na `master`). Pull requests #1, #4 a #7 e #11 a #16 mesclados; 17 testes pytest verdes no GitHub Actions com cobertura de 90% (mínimo 70%).

*Ponto de partida (02/12/2026): sem tags nem releases, 5 commits em `master`, PR #1 e #4 mesclados, 9 testes e o workflow sem cobertura.*

## Pré-requisitos (checklist de release)
- [x] PR com `.gitignore`, `.env.example`, workflow com cobertura e `tests/test_workflow.py` mesclado (PR #5)
- [x] `os_ofb.db`, `__pycache__/` e `.coverage` removidos do Git (commit `ac0881a`, PR #5)
- [x] Actions verde na última alteração de `master`, com cobertura ≥ 70% (90%)
- [x] README testado em clone limpo (04/12/2026, 5 min 38 s, registrado no `handover.md`)
- [x] Kit A01–A12 e Fichas versionados em `docs/`
- [x] Defeitos conhecidos registrados como issues (#2, #3, #8, #9 e #10)

## Passos de publicação
```bash
git checkout master && git pull
python -m venv .venv && source .venv/bin/activate   # Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest --cov=app --cov=models --cov=forms --cov=config --cov-fail-under=70
git tag -a v1.0.0 -m "OS_OFB_CEUB v1.0.0"
git push origin v1.0.0
```
No GitHub: **Releases → Draft a new release → tag v1.0.0** e colar as notas abaixo.

## Notas de versão (modelo)
**v1.0.0 — OS_OFB_CEUB**
- Autenticação com hash de senha, sessão HttpOnly/SameSite, CSRF e limite de tentativas de login.
- Autorização por perfil (admin, gestor, fiscais técnico/requisitante/administrativo, contratada).
- Cadastro de contratos e OS/OFB; workflow de 12 estados com ciclo de correção e evidência obrigatória.
- Trilha de auditoria, painel, pesquisa e relatório CSV.
- Troca de senha do usuário (PR #1).
- Rota `/health` para verificar a aplicação e o banco.
- Testes pytest e integração contínua no GitHub Actions; cobertura mínima de 70% (ADR-004).
- **Limitações conhecidas:** SQLite; servidor de desenvolvimento do Flask; `SECRET_KEY` padrão e senhas de demonstração (defina `SECRET_KEY` fora da demo); sem glosa/sanção automática.

## Configuração e segredos
| Variável | Uso | Padrão |
| :--- | :--- | :--- |
| `SECRET_KEY` | Assinatura de sessão e CSRF | valor de desenvolvimento (trocar) |
| `DATABASE_URL` | Banco SQLAlchemy | `sqlite:///os_ofb.db` na pasta do projeto |
| `COOKIE_SECURE` | `1` para cookie só em HTTPS | `0` |

## Banco e dados iniciais
`seed()` roda ao importar `app.py`: cria as tabelas, 6 usuários de demonstração e o contrato `CT-001/2026` se não existirem. Em release limpa, o banco nasce no primeiro `python app.py`.

## Log e saúde
- Negócio: tabela `AuditLog` (tela `/audit`, perfis admin e gestor).
- Verificação de saúde: `GET /health` (sem login) responde 200 com `{"status":"ok","database":"ok"}`; responde 503 se o banco falhar. Use após subir o sistema.
- Log de aplicação: ainda não existe (fica para uma próxima versão).

## Rollback e recuperação
1. Parar a aplicação.
2. Copiar `os_ofb.db` para `os_ofb.db.bak` antes de qualquer atualização.
3. Voltar o código: `git checkout v<versão anterior>`.
4. Se o esquema mudou, restaurar `os_ofb.db.bak` (não há migrações automáticas).

## Critério para declarar a release disponível
Tag publicada, Release com notas, Actions verde, cobertura medida, README seguido em clone limpo sem apoio oral. Situação: atendido, exceto que o clone limpo foi feito pelo próprio autor; a retomada por outra pessoa segue pendente (A11).

## Responsável
Bernardo Rizzone Sousa Vale de Araujo.
