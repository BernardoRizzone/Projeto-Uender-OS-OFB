# OS/OFB Lab (OS_OFB_CEUB)

Aplicação didática de fiscalização de contratos: emite **OS/OFB** (Ordem de Serviço / Ordem de Fornecimento de Bens) e conduz cada uma por 12 estados até o pagamento, com **autenticação, autorização por perfil, CRUD, workflow com ciclo de correção, trilha de auditoria, pesquisa e relatórios**. Persistência em SQLite; arquitetura em camadas (Flask + SQLAlchemy).

Projeto Integrador de Engenharia de Software · CEUB · Prof. Uender Amaral · Autor: Bernardo Rizzone Sousa Vale de Araujo.

## Requisitos
Python 3.10 ou superior e Git.

## Execução

**Windows PowerShell**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

**Linux/WSL2**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Acesse `http://127.0.0.1:5000`. Para verificar se está no ar, abra `http://127.0.0.1:5000/health`. Na primeira execução o banco `os_ofb.db` é criado com 6 usuários de demonstração e o contrato `CT-001/2026`.

| Usuário | Perfil |
| :--- | :--- |
| `admin` | administrador |
| `gestor` | gestor do contrato |
| `fiscaltec` | fiscal técnico |
| `fiscalreq` | fiscal requisitante |
| `fiscaladm` | fiscal administrativo |
| `contratada` | contratada |

As senhas de demonstração estão no `seed()` de `app.py`. **Use-as apenas na demonstração.**

## Configuração
Copie `.env.example` e exporte as variáveis antes de rodar.

| Variável | Uso | Padrão |
| :--- | :--- | :--- |
| `SECRET_KEY` | Assinatura de sessão e CSRF (obrigatória fora da demo) | valor de desenvolvimento |
| `DATABASE_URL` | Banco SQLAlchemy | `sqlite:///os_ofb.db` |
| `COOKIE_SECURE` | `1` para cookie só em HTTPS | `0` |

## Testes e cobertura
```bash
python -m pytest --cov=app --cov=models --cov=forms --cov=config --cov-report=term-missing
```
O GitHub Actions (`.github/workflows/testes.yml`) executa a suíte a cada push e pull request e falha se a cobertura ficar abaixo de 70% (ADR-004). Os testes usam um banco temporário.

## Ver o banco com o DB Browser for SQLite
Baixe em https://sqlitebrowser.org/dl/ , abra `os_ofb.db`, aba *Browse Data*, tabela `user`.

## Roteiro da demonstração
1. Entre como `gestor`, cadastre um contrato e emita uma OS.
2. Entre como `contratada`, registre a entrega.
3. Entre como `fiscaltec`, faça o recebimento provisório e avalie a qualidade.
4. Registre **não conformidade** e veja a OS ir para demanda de correção; como `contratada`, registre a correção (ciclo de correção).
5. Use `fiscaladm` para aderência, regularidades e liquidação.
6. Abra Relatórios e exporte o CSV.
7. Entre como `admin` ou `gestor` e inspecione a trilha de auditoria.

## Estrutura
| Caminho | Conteúdo |
| :--- | :--- |
| `app.py` | Rotas, tabela `TRANSITIONS`, perfis, auditoria, `seed()` |
| `models.py` | User, Contract, ServiceOrder, WorkflowEvent, AuditLog |
| `forms.py` | Formulários e validação |
| `config.py` | Configuração por variáveis de ambiente |
| `templates/`, `static/` | Telas e CSS |
| `tests/` | Testes pytest |
| `docs/` | Gestão (Kit A01–A12), Caderno (Fichas 1–10), ADRs, modelagem, release, defesa |

## Documentação
- [Requisitos, histórias e MoSCoW](docs/projeto/requisitos.md)
- [Modelagem: arquitetura, dados e fluxo](docs/projeto/modelagem.md)
- [Decisões de arquitetura (ADR)](docs/adr/README.md)
- [Plano de gerenciamento](docs/gestao/plano-simplificado.md) e [Kit A01–A12](docs/gestao/Kit_Artefatos_OS_OFB_Bernardo.xlsx)
- [Fichas 1 a 10](docs/caderno/fichas-1-a-10.md)
- [Plano de release](docs/release/plano-de-release.md) e [roteiro de retomada](docs/release/handover.md)
- [Roteiro de defesa](docs/defesa/roteiro-de-defesa.md)
- [Quadro Kanban (GitHub Projects)](https://github.com/users/BernardoRizzone/projects/1)

## Segurança demonstrada
- Senhas com hash Werkzeug, sessões HttpOnly/SameSite, CSRF em formulários, autorização por perfil no servidor, limite simples de tentativas de login, validação de entrada, ORM contra injeção SQL e cabeçalhos CSP/X-Frame-Options.
- Em produção: defina `SECRET_KEY`, TLS, `COOKIE_SECURE=1`, banco gerenciado, logs centralizados, cofre de segredos, backup e monitoramento.

## Licença e uso
Uso acadêmico. Assinatura acadêmica: CEUB · Professor Uender Amaral.
