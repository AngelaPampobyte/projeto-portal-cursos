from flask import Flask
app = Flask (__name__)


@app.route("/media/<float:nota1>/<float:nota2>")
def inicio(nota1, nota2):
    media = nota1+nota2/2
    return f"a media das notas é {media}"


