from flask import Flask, render_template, request
app = Flask (__name__)


@app.route("/")
def inicio():

    paginainicio = """
    <html>
      <head>
      </head>
    
      <body>
      <center>
      
      <h1><a href="/cadastro">CADASTRO DE ALUNOS!</a></h1>
       

      <center>
      
      </body>
    
    </html>

    
    """
    return paginainicio
    

@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "GET":
        return render_template("cadastro.html")

    if request.method == "POST":
       nome = request.form.get("nome", "").strip()
       curso = request.form.get("curso", "")

    if nome == "":
         return "<h2>preencha todos os campos</h2>"

    return f"<h1>Cadastro confirmado: bem vindo(a) {nome} ao curso {curso}</h1>"

    return render_template("cadastro.html")

if __name__ == "__main__":
    app.run(debug=True)
