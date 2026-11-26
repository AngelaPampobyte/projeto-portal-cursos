### Contextos
aqui vou adicionar informações importantes, comandos e anotações referentes aos meus estudos, ao longo que o projeto é desenvolvido.


### Anotações estudos:

O usuário utiliza o navegador para solicitar uma página ou funcionalidade
O navegador(cliente) envia uma requisição HTTP para um servidor
o servidor devolve a resposta
navegador apresenta o conteudo
e no caso de uma aplicação real, pode-se consultar ou atualizar um banco de dados.

de primeira etapa, para o portal, devo:

- Criar uma pasta exclusiva para o projeto.
- Criar um ambiente virtual para isolar dependências.
- Instalar Flask dentro do ambiente virtual.
- Executar o servidor local para testar no navegador

Feito isso, a próxima etapa do projeto é receber dados de formulários html através de "request.form."
e compreender diferenças dos métodos http, get, post
processar os dados recebidos com python e devolver uma resposta
pra isso, foi feito
- cadastro de aluno com nome e curso
- estudo prático do que acontece ao clicar em enviar
no exemplo a fins didáticos, o navegador e servidor estarão na mesma máquina

o teste funcionou tranquilamente, e ao clicar em enviar, aparece os dados na URL.

metodos http:
GET: usado quando navegador solicita uma página ou consulta informações
ex: abrir /disciplinas para ver uma lista
parametros de consulta podem aparecer na URL, depois do caractere ?
! não deve ser usados para dados sensíveis ou importantes
na etapa atual, sera uusado para exibir o formulário de cadastro.

POST:
envia dados ao servidor para processamento
ou seja, os nomes e disciplinas escritos no formulário
os dados agora são enviados no corpo da requisição, e não como parametros na URL
o POST sozinho NÃO criptografa dados. O que protege a comunicação em trânsito é o HTTPS

criaramos a primeira rota para cadastro no nosso portal.
methods=["GET", "POST"] dentro do parametro da rota, atualiza a rota a receber get e post.

para a acessar a página, podemos colocar: if request.method == "GET":    return render_template("cadastro.html
')

e para receber os dados no python, utiliza-se request.method == "POST".
request.form vai acessar os dados enviados pelo formulario
.get vai buscar o valor associado ao nome que a gente atribuiu, devemos guardar em outras variaveis se for mostrar com um return. (posso colocar uma tag html no return)

Feito isso, a próxima etapa é uma introdução a validação no servidor
pode se fazer direto na função de primeira, para teste. 

Atividade prática — sistema acadêmico
Flask + SQLite • Material de apoio ao docente 33
Crie o projeto usando academico.db.
Crie alunos com id, nome, curso e email.
Construa formulário com nome, curso e email.
Implemente POST para inserir com SQL parametrizado.
Implemente GET /alunos para listar os registros.
Implemente a manutenção, exclusão e consulta. Realize testes

comandos código:
"nome", "").strip() remove espaços no inico e fim do texto digitado
também pode-se adicionar um if simples para verificar texto vazio. pode-se usar o return para avisar o erro.

Por que validar no servidor? Porque o usuário pode desativar ou contornar controles do navegador.

feito, tudo funcionando. agora vou executar a primeira atividade pratica:
• Desenvolva um formulário para cadastro de disciplinas.
• Campos: nome da disciplina, código, carga horária e professor.
• Envie os dados com POST para a rota /disciplina.
• Recupere os valores no Flask usando request.form.
• Exiba uma confirmação contendo todos os dados recebidos.
• Valide se o nome da disciplina foi preenchido.

critério de pronto:
- [] commit feito e rota de disciplina criada.

verificação com try except direto no servidor, converte a carga horária e valida.

proxima etapa, agora que os alunos são registrados no banco e mostrados, podemos usar os outros elementos do crud para gerenciar esses alunos

comando ambiente virtual:
py -m venv .venv
.venv\Scripts\activate

comando instalação flask:
python -m pip install Flask
e para verificar
python -m pip show flask

executar servidor flask:
python -m flask --app portal run --debug

recurso que carrega biblioteca da pasta templates:
import Flask, render_template, request
request permite consultar requisição recebida.

html, comandos novos:
agora dentro da tag do formulario, especifica a rota e o método (post)
label para categorias

tipo do botão é submit.
depois do input text, finalizar com required

name é o ideal para envio tradicional do formulario.


## duvidas
return render_template("cadastro.html") estar no final do if request, o que faz na sequencia lógica, retorna a página em branco depois do cadastro ser enviado?

o que faz as linhas
if __name__ == "__main__":
app.run(debug=True)

quando coloquei o primeiro teste de validação no código, não apareceu a mensagem de erro que eu esperava, mas um warning automático que não deixa enviar nada em branco.

não sei se entendi tão bem a lógica da verificação: carga_texto = request.form.get("carga_horaria", "0")
try:
carga_horaria = int(carga_texto)
if carga_horaria <= 0:
return "Carga horária deve ser maior que zero."
except ValueError:
return "Informe a carga horária usando números inteiros."


não entendi muito bem a logica por tras dos comandos
@app.route("/alunos")
def listar():
conexao = sqlite3.connect("alunos.db")
conexao.row_factory = sqlite3.Row
alunos = conexao.execute(
"SELECT * FROM alunos ORDER BY nome"
).fetchall()
conexao.close()
return render_template("lista.html", alunos=alunos)

questões para estudar:
1. Qual é a finalidade mais comum do método POST?
• 2. Qual expressão recupera o campo nome enviado pelo formulário?
• 3. Qual é a função de render_template()?
• 4. Por que o atributo name é importante em um formulário?
• 5. Por que devemos validar os dados também no servidor?
• Responda individualmente e depois compare as respostas com um colega

1. Qual módulo Python permite trabalhar com SQLite?
2. Qual comando SQL insere uma linha?
3. O que commit() realiza?
4. Qual comando SQL consulta dados?
5. O que fetchall() retorna?
6. Por que usar parâmetros ? nas instruções SQL?