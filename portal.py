from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import re
app = Flask (__name__)
app.secret_key = "qualquer-texto-longo-e-dificil"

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

def validar_dados(nome, curso, email):
    if not email:
        return "O email é obrigatório."


    if not nome:
        return "O nome é obrigatório"

    if len(nome) <3:
        return "Por favor, digite um nome válido."

    if len(email) <3 or "@" not in email or ".com" not in email:
            return "Por favor, digite um email válido."

    if any(char.isdigit() for char in nome):
        return "Por favor, digite um nome válido."

    cursos_validos = ['ADS', 'SI', 'GTI']

    if curso not in cursos_validos:
         return "Curso inválido"

    return None

   ## if not re.match(r'^[A-Za-zÀ-ÖØ-öø-ÿ\s]+$',nome):
     ##   return "Por favor, digite um nome válido."

    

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

    texto = request.args.get("pesquisa", "").strip()

    if texto:
        alunos = conexao.execute("SELECT * FROM alunos WHERE nome LIKE ? ORDER BY nome", (f"%{texto}%",)
                                
                
                ).fetchall()
        conexao.commit()
        print("busca específica")
        conexao.close()
        if not alunos:
            flash("Nenhum aluno econtrado", "erro")
            return render_template("lista.html", alunos=alunos, texto=texto)
        
        return render_template("lista.html", alunos=alunos)
    else:
       print("conexao iniciada - listar alunos")
       alunos = conexao.execute("""
       SELECT * FROM alunos ORDER BY nome
      
      """).fetchall() 
    ## nomeindicado = request.form.get("nomes", "")
      ## if nomes != ""
   ## alunos = conexao.execute(
     ##   "SELECT * FROM alunos WHERE nome = ?",
      ##(nomes)
       ##).fetchall()
    ## if nome ...

       
    
       conexao.close()
       print("conexao encerrada")

       return render_template("lista.html", alunos=alunos)


@app.route("/excluiraluno/<int:id>", methods=["POST"])
def excluir(id):
    conexao = sqlite3.connect("alunos.db")
    try:
        conexao.execute(
            "DELETE from alunos WHERE id = ?",(id,)
                        
        )
        conexao.commit()
        flash("aluno excluido", "sucesso")
        print("aluno excluido")        
    finally:
        conexao.close()
    return redirect(url_for("listaralunos"))  
 




@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
   conexao = sqlite3.connect("alunos.db")

  
   try:  
     ## post -- "salvar alterações"
      if request.method == "POST":

           nome = request.form.get("nomenovo", "").strip()
           curso = request.form.get("cursonovo")
           email = request.form.get("emailnovo", "").strip()

            
            
           ##if not nome or not curso or not email:
             ##   flash("preencha todos os campos", "erro")
               ## print("preencha todos os campos")
            
           erro = validar_dados(nome, curso, email)  

           if erro:
                    flash(erro, "erro")
                    
                    
                    aluno = conexao.execute(
                    "SELECT * FROM alunos WHERE id = ?", (id,)
                             ).fetchone()
                    return render_template("editar.html", aluno=aluno)

           
           conexao.execute(
            " UPDATE alunos SET nome = ?, curso = ?, email = ? WHERE id = ? ",(nome, curso, email, id)
        
           )
           conexao.commit()
           flash("cadastro atualizado!", "sucesso")
           print("cadastro atualizado!")
           return redirect(url_for("listaralunos"))

      ## get -- "editar"
      aluno = conexao.execute(" SELECT * FROM alunos WHERE id = ?",(id,)).fetchone() 

      if aluno is None:
            flash("Aluno não encontrado ou inexistente.", "erro")
            return redirect(url_for("listaralunos"))

      ## ja q o id do aluno q ta na url, existe no banco, ent vc pode ir pra pagina de edicao   
      return render_template("editar.html", aluno=aluno)
   finally:
       conexao.close()



@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():

  try:
    conexao = sqlite3.connect("alunos.db") 
    if request.method == "GET":
        return render_template("cadastro.html")

    if request.method == "POST":
       
       
       nome = request.form.get("nome", "").strip()
       curso = request.form.get("curso", "")
       email = request.form.get("email", "").strip()

    erro = validar_dados(nome, curso, email)
    if erro:
        flash(erro, "erro")
        return render_template("cadastro.html")

    
    
    ##if nome == "" or curso == "" or email == "":
      ##  return "<h2>preencha todos os campos</h2>"
    

    existente = conexao.execute(
        """
        SELECT id FROM alunos WHERE email = ?

        """, (email,)
        ).fetchone()

    if existente:
        flash ("Email ja cadastrado nesse curso, favor contatar o suporte", "erro")
        return redirect(url_for("cadastro"))

    if not existente:

     
     print("conexao iniciada")
     conexao.execute(
       "INSERT INTO alunos (nome, curso, email) VALUES (?, ?, ?)",
       (nome, curso, email)

     )
     print("aluno registrado")
     conexao.commit()
  finally: 
     conexao.close()
  return redirect(url_for("listaralunos"))
   
    
  ##  return f"<h1>Cadastro confirmado: bem vindo(a) {nome} ao curso {curso}</h1>"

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