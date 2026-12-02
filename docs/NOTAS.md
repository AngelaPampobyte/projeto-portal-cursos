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



próxima etapa: banco de dados, para registrar esses dados de modo que não deixemde existir ao encerrar o servidor com sqlLite
adequado para demosntrações protótipos e aplicações pequenas
iremos implementar o CRUD (CREATE, READ, UPDATE, DELETE)

Na etapa READ, vou criar rota listaalunos para retornar uma lista de todos os alunos registrados no banco até então. 
conexao.row_factory = sqlite3.Row  vai possibilitar acessar as colunas do banco de dados pelo nome que
demos a elas na tabela. Isso facilita bastante no html
conexion execute vai apontar para os resultados da consulta. como vamos fechar a conexão com o banco de dados
é interessante de se colocar as informações obtidas dentro de uma variavel (no caso, alunos) para podermos usa-las depois. (alunos=alunos) creio que indica o nome usado no html e o nome usado no flask, para repassar esses dados de um pra outro.

fetchall é a chave de ouro. Ele pega todas as linhas retornadas pelo conexao.execute e transforma em uma lista ordenada.

nota: metodo get já é aceito por padrão!



ao criar a lista, usase um loop dentro da linha
cada ciclo do loop vai criar uma linha nessa tabela
e o loop vai percorrer cada aluno consultado.

nesta etapa, vamos aplicar update e delete, baseando-se sempre no id fornecido
e também aplicar a filtragem de alunos dado informação fornecida

Jinja2 apresenta no HTML os registros consultados.
A persistência é comprovada após reiniciar a aplicação.

NAME TEM QUE ESTAR NO SELECT E NAO NO OPTION

exclusão: não foi criada uma pagina html nova, nem outro link href,
mas sim um formulario dentro da lista com um botão do tipo submição, e o formulário é do tipo POST e chama a função excluir da rota excluir aluno,
a confirmação acontece no onsubmit
onsubmit="return confirm('Deseja realmente excluir?');"



agora, vai ser implementa mais maneiras de validar as informações, juntamente de uma ferramenta de busca pra fechar.
é ideial que sempre tenha retorno, no caso da função de validação, devo colocar return none no fim, caso não haja erros.

Ordem: receber, validar, aplicar regra de
negócio, acessar banco, gravar e fechar
conexão.


agora vou implementar a busca!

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

ção para Internet 29
Quiz — questões 1 a 3
1. Por que validar no servidor?
Pois não podemos confiar apenas nos dados que vem do navegador! ajudam a deixar a interface amigável, 
mas não substituem a verificação no servidor, pois um mal intencionado pode facilmente burlar essas validações

A) Substitui o banco
B) O cliente pode ser manipulado x
C) Dispensa HTML
D) Acelera o Wi-Fi
E) Remove o Flask
2. O que strip() faz?
A) Apaga o banco
B) Ordena registros
C) Remove espaços das extremidades x
D) Cria tabela
E) Fecha conexão ILP-104 • Programação para Internet 30
Quiz — questões 4 e 5
4. O operador LIKE é usado para:
A) Excluir tabelas
B) Pesquisar padrões de texto x
C) Criar chaves primárias
D) Atualizar senhas
E) Fechar conexões
5. Qual bloco garante execução de limpeza?
A) if B) for C) finally D) return E) import c


conexao = conectar_banco()
try:
conexao.execute(
"INSERT INTO alunos (nome, curso) VALUES (?, ?)",
(nome, curso)
)
conexao.commit()
except sqlite3.IntegrityError:
flash("Não foi possível gravar: dado duplicado.", "erro")
except sqlite3.Error:
flash("Erro ao acessar o banco de dados.", "erro")
finally:
conexao.close()


porque editar e excluir foram orientados a serem feitos de um jeito diferente
onde editar chama a função com href e o excluir não, utiliza formulario com submit

. Qual módulo Python permite trabalhar com SQLite?
O sqlite3
2. Qual comando SQL insere uma linha?
INSERT INTO nomedacoluna VALUES ('valores', 'na', 'ordem', 'certa')
3. O que commit() realiza?
Confirma a estrutura SQL para ser enviada ao SQLITE
4. Qual comando SQL consulta dados?
SELECT FROM
5. O que fetchall() retorna?
recupera todas as linhas retornadas e transforma em uma lista ordenada
6. Por que usar parâmetros ? nas instruções SQL?
para diminuir o risco de SQL injection, é boa prática de segurança



- 1 
return render_template("cadastro.html") estar no final do if request, o que faz na sequencia lógica, retorna a página em branco depois do cadastro ser enviado?

- 2 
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

questões para estudar:
- 1. Qual é a finalidade mais comum do método POST?
É utilizado para enviar dados para o servidor Python no corpo da requisição.

• 2. Qual expressão recupera o campo nome enviado pelo formulário?
nome = request.form.get("nome", "").strip() ##strip é só verificação
• 3. Qual é a função de render_template()?
puxar uma página html da pasta templates
• 4. Por que o atributo name é importante em um formulário?
o valor contigo em name, é o valor que vai nomear aquela "variavel, ou objeto" especifício, para que ele possa ser reconhecidod no python. id serve para processar a informação no java script, e name no servidor.
Então, se uma variável(pou informação, dado, enfim) no html fosse tirar um documento de identidade,
ela deverá ter:
id: o que vai identificar ela dentro de onde ela mora (html)
name: o que vai identificar ela fora de onde ela mora (no servidor)
• 5. Por que devemos validar os dados também no servidor?
Pois alguém com conhecimento e mal intencionado pode burlar o código presente no cliente, desfazendo as verificações que são feitas lá. É uma boa pratica verificar no servidor para garantir.
• Responda individualmente e depois compare as respostas com um colega

gabarito dos slides: 
1. POST envia dados ao servidor para processamento.
• 2. request.form.get("nome").
• 3. Carrega um arquivo HTML da pasta templates.
• 4. Identifica o campo cujo valor será enviado e recuperado no servidor.
• 5. Porque validações no navegador podem ser contornadas; o servidor precisa verificar os dados
recebidos.

## respostas
2 - app,run vai iniciar o servidor de desenvolvimento
criar_tabela vai preparar o banco antes de tudo
e o debug vai faciliar testes, mas nao deve ser usado em produção.