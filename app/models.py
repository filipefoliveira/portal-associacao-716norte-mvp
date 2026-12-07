from datetime import datetime, timezone
from . import db


class Comunicado(db.Model):
    __tablename__ = "comunicados"
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(140), nullable=False)
    conteudo = db.Column(db.Text, nullable=False)
    categoria = db.Column(db.String(40), nullable=False, default="Aviso")
    fixado = db.Column(db.Boolean, default=False)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))


class Demanda(db.Model):
    __tablename__ = "demandas"
    id = db.Column(db.Integer, primary_key=True)
    protocolo = db.Column(db.String(20), unique=True, nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
    titulo = db.Column(db.String(140), nullable=False)
    local_referencia = db.Column(db.String(160), nullable=False)
    descricao = db.Column(db.Text, nullable=False)
    contato_opcional = db.Column(db.String(60), nullable=True)
    status = db.Column(db.String(30), nullable=False, default="Recebida")
    resposta_gestao = db.Column(db.Text, nullable=True)
    criada_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
