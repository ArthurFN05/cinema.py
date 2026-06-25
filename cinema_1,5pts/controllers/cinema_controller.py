from flask import Blueprint, redirect, render_template, request, url_for

from models import Filme, Sala, Sessao, db

from datetime import datetime

ola = Blueprint(
    "cinema",
    __name__,
    url_prefix="/cinema"
)


@ola.route("/")
def index():

    sessoes = Sessao.listar_com_detalhes()

    return render_template(
        "cinema/lista_sessoes.html",
        sessoes=sessoes
    )


@ola.route(
    "/sessao/cadastrar",
    methods=["GET", "POST"]
)
def cadastrar_sessao():

    filmes = Filme.listar()
    salas = Sala.listar()

    if request.method == "POST":



        sessao = Sessao(
        filme_id = int(request.form(["filme_id"])),
        sala_id = int(request.form(["sala_id"])),
        data_hora = request.form(["data_hora"]),
        preco = float(request.form(["preco"]))
        )

        db.session.add(sessao)
        db.session.commit()

        return redirect(
            url_for("cinema.index")
        )

    return render_template(
        "cinema/formulario_sessao.html",
        filmes=filmes,
        salas=salas
    )