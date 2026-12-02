import os
import tempfile

import pytest

# Banco temporario: os testes nunca tocam o os_ofb.db do projeto.
# Precisa ser definido ANTES de importar o app (config.py le DATABASE_URL na importacao).
_TMP = tempfile.mkdtemp()
os.environ["DATABASE_URL"] = "sqlite:///" + os.path.join(_TMP, "teste.db").replace("\\", "/")

from app import app as flask_app  # noqa: E402


@pytest.fixture
def client():
    flask_app.config.update(
        TESTING=True,
        WTF_CSRF_ENABLED=False
    )
    with flask_app.test_client() as c:
        yield c
