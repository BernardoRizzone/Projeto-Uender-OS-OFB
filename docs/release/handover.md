# Roteiro de retomada (handover)

Objetivo: outra pessoa assume o OS/OFB sem apoio oral (Sommerville, cap. 9 e 25).

## O que é o sistema
Aplicação Flask + SQLite para fiscalização de contratos de TIC: emite OS/OFB e conduz cada uma por 12 estados até o pagamento, com perfis, evidência obrigatória e auditoria. Estrutura em `docs/projeto/modelagem.md`.

## Mapa do repositório
| Caminho | Conteúdo |
| :--- | :--- |
| `app.py` | Rotas, tabela `TRANSITIONS`, controle de perfil, auditoria, `seed()` |
| `models.py` | Entidades: User, Contract, ServiceOrder, WorkflowEvent, AuditLog |
| `forms.py` | Formulários e validação (WTForms) |
| `config.py` | Configuração por variáveis de ambiente |
| `templates/`, `static/` | Telas Jinja2 e CSS |
| `tests/` | Testes pytest |
| `.github/workflows/testes.yml` | Pipeline de testes |
| `docs/` | Gestão (Kit A01–A12), fichas, ADRs, modelagem, release, defesa |

## Subir o sistema (a partir de um clone limpo)
```bash
git clone https://github.com/BernardoRizzone/Projeto-Uender-OS-OFB.git
cd Projeto-Uender-OS-OFB
python -m venv .venv && source .venv/bin/activate     # Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py        # http://127.0.0.1:5000
```
Verificação rápida: abra `http://127.0.0.1:5000/health`; deve mostrar `{"database":"ok","status":"ok"}`.

Usuários de demonstração: `admin`, `gestor`, `fiscaltec`, `fiscalreq`, `fiscaladm`, `contratada` (senhas no `seed()`, só para demonstração).

## Rodar os testes
```bash
python -m pytest --cov=app --cov=models --cov=forms --cov=config --cov-report=term-missing
```

## Onde mexer para…
- **Mudar o fluxo da OS/OFB:** `TRANSITIONS` em `app.py` (e ADR-002, com teste).
- **Novo campo:** `models.py`, `forms.py`, template e teste; atualizar o diagrama em `modelagem.md`.
- **Nova decisão estrutural:** novo ADR em `docs/adr/`.

## Dívidas e riscos conhecidos
Regra de negócio dentro de `app.py`; SQLite; `SECRET_KEY` padrão; `admin` em todas as transições; limite de tentativas de login guardado em memória (reinicia com o processo); sem log de aplicação (a rota `/health` existe).

## Teste de retomada
Teste feito pelo próprio autor, em clone limpo, seguindo apenas o `README.md` e este roteiro. **Limitação:** não houve colega disponível, então a retomada por uma terceira pessoa não foi realizada; um teste por outra pessoa continua recomendado.

| Item | Resultado |
| :--- | :--- |
| Quem executou | Bernardo (autor; sem terceiro disponível) |
| Data | 04/12/2026 |
| Ambiente | Windows, PowerShell, Python 3.10+ |
| Procedimento | `git clone` em pasta nova → `python -m venv .venv` → ativar → `python -m pip install -r requirements.txt` → `python -m pytest` → `python app.py` |
| Sistema subiu só com este roteiro? | Sim |
| Tempo total (clone até o sistema no ar) | 5 min 38 s |
| `/health` | Respondeu `{"database":"ok","status":"ok"}` |
| Testes passaram? | Sim, 17 testes |
| Dúvidas que exigiram apoio oral | Nenhuma |
| Problemas encontrados | Nenhum |
