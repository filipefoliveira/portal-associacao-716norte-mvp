import os
from flask import Blueprint, render_template, request, redirect, url_for, flash
from . import db
from .models import Comunicado, Demanda

main_bp = Blueprint("main", __name__)
CHAVE_GESTAO = os.environ.get("PORTAL_GESTAO_KEY", "716norte-gestao")


def gerar_protocolo(proximo_id: int) -> str:
    return f"716N-2026-{proximo_id:03d}"


@main_bp.route("/")
def mural():
    comunicados = Comunicado.query.order_by(Comunicado.fixado.desc(), Comunicado.criado_em.desc()).all()
    return render_template("mural.html", comunicados=comunicados)


@main_bp.route("/demandas/nova", methods=["GET", "POST"])
def nova_demanda():
    if request.method == "POST":
        categoria = request.form.get("categoria", "").strip()
        titulo = request.form.get("titulo", "").strip()
        local_referencia = request.form.get("local_referencia", "").strip()
        descricao = request.form.get("descricao", "").strip()
        contato_opcional = request.form.get("contato_opcional", "").strip() or None

        if not categoria or not titulo or not local_referencia or not descricao:
            flash("Preencha todos os campos obrigatórios antes de enviar.", "erro")
            return render_template("nova_demanda.html"), 400

        ultimo = Demanda.query.order_by(Demanda.id.desc()).first()
        proximo_id = (ultimo.id + 1) if ultimo else 1
        protocolo = gerar_protocolo(proximo_id)

        demanda = Demanda(
            protocolo=protocolo,
            categoria=categoria,
            titulo=titulo,
            local_referencia=local_referencia,
            descricao=descricao,
            contato_opcional=contato_opcional,
            status="Recebida",
        )
        db.session.add(demanda)
        db.session.commit()

        flash(f"Demanda registrada com sucesso! Protocolo: {protocolo}", "sucesso")
        return redirect(url_for("main.listar_demandas", protocolo=protocolo))

    return render_template("nova_demanda.html")


@main_bp.route("/demandas")
def listar_demandas():
    categoria = request.args.get("categoria", "").strip()
    status = request.args.get("status", "").strip()
    protocolo_destaque = request.args.get("protocolo", "").strip()

    query = Demanda.query
    if categoria:
        query = query.filter_by(categoria=categoria)
    if status:
        query = query.filter_by(status=status)

    demandas = query.order_by(Demanda.criada_em.desc()).all()
    return render_template(
        "demandas.html",
        demandas=demandas,
        protocolo_destaque=protocolo_destaque,
        categoria_selecionada=categoria,
        status_selecionado=status,
    )


@main_bp.route("/gestao", methods=["GET", "POST"])
def gestao():
    if request.method == "POST":
        senha = request.form.get("senha_gestao", "").strip()
        if senha != CHAVE_GESTAO:
            flash("Chave de acesso da diretoria inválida.", "erro")
            return redirect(url_for("main.gestao")), 403

        acao = request.form.get("acao", "")
        if acao == "comunicado":
            titulo = request.form.get("titulo_com", "").strip()
            conteudo = request.form.get("conteudo_com", "").strip()
            categoria = request.form.get("categoria_com", "Aviso Oficial").strip()
            if titulo and conteudo:
                db.session.add(Comunicado(titulo=titulo, conteudo=conteudo, categoria=categoria, fixado=True))
                db.session.commit()
                flash("Comunicado publicado no Mural Oficial.", "sucesso")
        elif acao == "responder_demanda":
            demanda_id = request.form.get("demanda_id", type=int)
            demanda = db.session.get(Demanda, demanda_id)
            if demanda:
                demanda.status = request.form.get("status", demanda.status).strip()
                demanda.resposta_gestao = request.form.get("resposta_gestao", "").strip() or None
                db.session.commit()
                flash(f"Retorno oficial salvo para o protocolo {demanda.protocolo}.", "sucesso")

        return redirect(url_for("main.gestao"))

    demandas = Demanda.query.order_by(Demanda.criada_em.desc()).all()
    return render_template("gestao.html", demandas=demandas)
