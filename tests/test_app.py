import pytest
from app import create_app
from app.routes import gerar_protocolo


@pytest.fixture
def client():
    app = create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"})
    with app.test_client() as client:
        yield client


def test_gerar_protocolo_unitario():
    assert gerar_protocolo(1) == "716N-2026-001"
    assert gerar_protocolo(42) == "716N-2026-042"


def test_fluxo_registro_e_privacidade_integracao(client):
    resp = client.post(
        "/demandas/nova",
        data={
            "categoria": "Zeladoria e Limpeza",
            "titulo": "Poda de galho na calcada",
            "local_referencia": "Bloco B",
            "descricao": "Galho obstruindo passagem de pedestres",
            "contato_opcional": "61999990000",
        },
        follow_redirects=True,
    )
    assert resp.status_code == 200
    html = resp.data.decode("utf-8")
    assert "716N-2026-001" in html
    assert "Poda de galho na calcada" in html
    assert "61999990000" not in html


def test_validacao_campos_obrigatorios(client):
    resp = client.post("/demandas/nova", data={"categoria": "", "titulo": ""})
    assert resp.status_code == 400
