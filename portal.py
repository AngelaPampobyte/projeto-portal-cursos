from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
app = Flask (__name__)

##criar conexão com sqlite
##conexao = sqlite3.connect("alunos.db") ## vai criar alunos db automaticamente
##print("Conexão realizada!")
##conexao.close()

def criar_tabela():
    conexao = sqlite3.connect("alunos.db")
    print("conexao realizada - tabela criada")
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS alunos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            curso TEXT NOT NULL,
            email TEXT NOT NULL
        )
    """)

    conexao.commit()
    conexao.close()

criar_tabela()


@app.route("/")
def inicio():

    paginainicio = """
    <html>
      <head>
      </head>
    
      <body>
      <center>
      
      <h1><a href="/cadastro">CADASTRO DE ALUNOS!</a></h1>
      <h1><a href="/disciplina">CADASTRAR DISCIPLINA"</a>
       

      <center>
      
      </body>
    
    </html>

    
    """
    return paginainicio
    
##def conectar_banco():
  ## conexao = sqlite3.connect("alunos.db")
   ##print("conexao iniciada")
   ##return conexao


##consultade alunos
@app.route("/listaalunos")

def listaralunos():
    ##conectar_banco(conexao)
    conexao = sqlite3.connect("alunos.db")
    conexao.row_factory = sqlite3.Row ##util no html dps!!

    print("conexao iniciada - listar alunos")
    alunos = conexao.execute("""
     SELECT * FROM alunos ORDER BY nome
      
      """).fetchall()


       
    
    conexao.close()
    print("conexao encerrada")

    return render_template("lista.html", alunos=alunos)



   



@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "GET":
        return render_template("cadastro.html")

    if request.method == "POST":
       nome = request.form.get("nome", "").strip()
       curso = request.form.get("curso", "")
       email = request.form.get("email", "").strip()

    if nome == "" or curso == "" or email == "":
        return "<h2>preencha todos os campos</h2>"


    conexao = sqlite3.connect("alunos.db")
    print("conexao iniciada")
    conexao.execute(
       "INSERT INTO alunos (nome, curso, email) VALUES (?, ?, ?)",
       (nome, curso, email)

    )
    print("aluno registrado")
    conexao.commit()
    
    conexao.close()
   
    return redirect(url_for("listaralunos"))
    
    return f"<h1>Cadastro confirmado: bem vindo(a) {nome} ao curso {curso}</h1>"

    ##return render_template("cadastro.html")



@app.route("/disciplina", methods=["GET", "POST"])
def cadastrodisciplina():
    if request.method == "GET":
       return render_template("cadastrodisciplinas.html")

    if request.method == "POST":
        nomedic = request.form.get("nomedic", "").strip()
        codigodic = request.form.get("codigodic", "").strip()
        cargah = request.form.get("cargah", "0")
        try:
            carga_final = (int(cargah)) ## conversão
            if carga_final <= 0:
                ##flash("Carca horária deve ser maior que zero.")
                
             return render_template("cadastrodisciplinas.html")
                      
            
        except ValueError:
            return "informe usando apenas numeros inteiros."
        professor = request.form.get("professordic", "").strip()

    return f"<h1>DISCIPLINA REGISTRADA {nomedic} - {codigodic} - {cargah} - {professor}"

    return render_template("cadastrodisciplinas.html")

if __name__ == "__main__":
 app.run(debug=True)