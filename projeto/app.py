from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

ARQUIVO = "database/filmes.json"


def carregar_json():

    os.makedirs("database", exist_ok=True)

    if not os.path.exists(ARQUIVO):
        with open(ARQUIVO, "w", encoding="utf-8") as f:
            json.dump([], f)

    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)

    except json.JSONDecodeError:
        return []


def salvar_json(filmes):

    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(filmes, f, indent=4, ensure_ascii=False)


@app.route("/")
def index():

    filmes = carregar_json()

    return render_template("index.html", filmes=filmes)


@app.route("/criar", methods=["GET", "POST"])
def criar():

    if request.method == "POST":

        filmes = carregar_json()

        filme = {
            "titulo": request.form.get("titulo"),
            "genero": request.form.get("genero"),
            "ano": request.form.get("ano"),
            "nota": request.form.get("nota"),
            "descricao": request.form.get("descricao")
        }

        filmes.append(filme)

        salvar_json(filmes)

        return redirect(url_for("index"))

    return render_template("criar.html")


@app.route("/deletar/<int:id>")
def deletar(id):

    filmes = carregar_json()

    if 0 <= id < len(filmes):

        filmes.pop(id)

        salvar_json(filmes)

    return redirect(url_for("index"))


@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):

    filmes = carregar_json()

    if not (0 <= id < len(filmes)):
        return redirect(url_for("index"))

    if request.method == "POST":

        filmes[id] = {
            "titulo": request.form.get("titulo"),
            "genero": request.form.get("genero"),
            "ano": request.form.get("ano"),
            "nota": request.form.get("nota"),
            "descricao": request.form.get("descricao")
        }

        salvar_json(filmes)

        return redirect(url_for("index"))

    return render_template(
        "editar.html",
        filme=filmes[id],
        id=id
    )


if __name__ == "__main__":
    app.run(debug=True) 