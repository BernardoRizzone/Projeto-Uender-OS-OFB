"""Testes da rota /health (RF-16): verificacao de saude da aplicacao e do banco."""
from app import db


def test_health_responde_ok_sem_login(client):
    resp = client.get("/health")

    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok", "database": "ok"}


def test_health_devolve_503_se_o_banco_falhar(client, monkeypatch):
    def banco_fora(*args, **kwargs):
        raise RuntimeError("banco indisponivel")

    monkeypatch.setattr(db.session, "execute", banco_fora)

    resp = client.get("/health")

    assert resp.status_code == 503
    assert resp.get_json() == {"status": "erro", "database": "indisponivel"}
