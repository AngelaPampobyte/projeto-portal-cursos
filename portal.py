from flask import Flask, render_template, request
app = Flask (__name__)

@app.route("/cadastro", methods=["GET", "POST"])
def acessarpagina():
 if request.method == "GET":
    return render_template("cadastro.html")

