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

def test_gestao_resposta_oficial_e_chave_invalida(client):
    client.post(
        "/demandas/nova",
        data={
            "categoria": "Iluminacao e Seguranca",
            "titulo": "Poste apagado proximo ao comercio",
            "local_referencia": "Bloco D",
            "descricao": "Lampada sem acender a noite",
        },
    )
    negado = client.post(
        "/gestao",
        data={
            "senha_gestao": "senha-errada",
            "acao": "responder_demanda",
            "demanda_id": 1,
            "status": "Em analise",
            "resposta_gestao": "Encaminhado para avaliacao",
        },
    )
    assert negado.status_code == 403

    ok = client.post(
        "/gestao",
        data={
            "senha_gestao": "716norte-gestao",
            "acao": "responder_demanda",
            "demanda_id": 1,
            "status": "Resolvida",
            "resposta_gestao": "Atendimento concluido pela administracao",
        },
        follow_redirects=True,
    )
    assert ok.status_code == 200
    assert "Atendimento concluido pela administracao" in ok.data.decode("utf-8")
