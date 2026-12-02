"""Testes do workflow da OS/OFB e da autorizacao por perfil.

Protegem os requisitos RF-08 (ciclo de correcao) e RF-09 (autorizacao por perfil)
da matriz de rastreabilidade (docs/caderno/fichas-1-a-10.md, Ficha 3) e o ADR-002.
"""
from app import app as flask_app, db
from models import ServiceOrder, User

SENHAS = {
    "gestor": "Gestor@123",
    "contratada": "Empresa@123",
    "fiscaltec": "Fiscal@123",
}


def entrar(client, usuario):
    return client.post("/login", data={"username": usuario, "password": SENHAS[usuario]},
                       follow_redirects=True)


def emitir_os(client, numero):
    entrar(client, "gestor")
    resp = client.post("/orders/new", data={
        "number": numero, "contract_id": 1, "kind": "OS",
        "description": "Servico de teste", "value": "100.00", "due_date": "2026-12-31",
    })
    assert resp.status_code == 302
    return int(resp.headers["Location"].rstrip("/").split("/")[-1])


def transicionar(client, usuario, os_id, acao, notas="Evidencia de teste"):
    entrar(client, usuario)
    return client.post(f"/orders/{os_id}/transition", data={"action": acao, "notes": notas})


def status_de(numero):
    with flask_app.app_context():
        return ServiceOrder.query.filter_by(number=numero).one().status


def test_ciclo_de_correcao_completo(client):
    """RF-08: nao conforme -> demanda de correcao -> contratada corrige -> volta ao recebimento provisorio."""
    os_id = emitir_os(client, "T-CICLO-01")
    assert status_de("T-CICLO-01") == "emitida"

    transicionar(client, "contratada", os_id, "entregar")
    assert status_de("T-CICLO-01") == "recebimento_provisorio"

    transicionar(client, "fiscaltec", os_id, "receber_provisorio")
    assert status_de("T-CICLO-01") == "avaliacao_qualidade"

    transicionar(client, "fiscaltec", os_id, "nao_conforme")
    assert status_de("T-CICLO-01") == "demanda_correcao"

    transicionar(client, "contratada", os_id, "corrigido")
    assert status_de("T-CICLO-01") == "recebimento_provisorio"

    with flask_app.app_context():
        eventos = ServiceOrder.query.filter_by(number="T-CICLO-01").one().events
        assert len(eventos) == 5  # emitir + 4 transicoes: trilha completa


def test_fiscal_nao_executa_a_correcao_da_contratada(client):
    """RF-09: so a contratada (ou admin) registra a correcao."""
    os_id = emitir_os(client, "T-RBAC-01")
    transicionar(client, "contratada", os_id, "entregar")
    transicionar(client, "fiscaltec", os_id, "receber_provisorio")
    transicionar(client, "fiscaltec", os_id, "nao_conforme")
    assert status_de("T-RBAC-01") == "demanda_correcao"

    transicionar(client, "fiscaltec", os_id, "corrigido")
    assert status_de("T-RBAC-01") == "demanda_correcao"


def test_acao_fora_do_estado_atual_e_recusada(client):
    """RF-09: acao que nao existe no estado atual nao altera o status."""
    os_id = emitir_os(client, "T-RBAC-02")
    transicionar(client, "gestor", os_id, "pagar")
    assert status_de("T-RBAC-02") == "emitida"


def test_transicao_exige_evidencia(client):
    """Evidencia obrigatoria (TransitionForm: minimo de 5 caracteres)."""
    os_id = emitir_os(client, "T-EVID-01")
    transicionar(client, "contratada", os_id, "entregar", notas="")
    assert status_de("T-EVID-01") == "emitida"


def test_contratada_nao_cadastra_contrato_nem_ve_auditoria(client):
    """RF-09: rotas restritas devolvem 403 para perfil sem permissao."""
    entrar(client, "contratada")
    assert client.get("/contracts/new").status_code == 403
    assert client.get("/audit").status_code == 403


def test_trocar_senha_com_sucesso(client):
    """RF-04: caminho feliz da troca de senha (usuario criado so para o teste)."""
    with flask_app.app_context():
        u = User(name="Temp", username="temp_troca", email="temp_troca@aula.local",
                 role="fiscal_tecnico")
        u.set_password("Antiga@123")
        db.session.add(u)
        db.session.commit()

    client.post("/login", data={"username": "temp_troca", "password": "Antiga@123"},
                follow_redirects=True)
    resp = client.post("/change-password", data={
        "current_password": "Antiga@123",
        "new_password": "Nova@12345",
        "confirm_password": "Nova@12345",
    }, follow_redirects=True)
    assert "Senha alterada com sucesso!".encode() in resp.data

    with flask_app.app_context():
        assert User.query.filter_by(username="temp_troca").one().check_password("Nova@12345")
