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

metodos http:
GET: usado quando navegador solicita uma página ou consulta informações
ex: abrir /disciplinas para ver uma lista
parametros de consulta podem aparecer na URL, depois do caractere ?
! não deve ser usados para dados sensíveis ou importantes
na etapa atual, sera uusado para exibir o formulário de cadastro.

comando ambiente virtual:
py -m venv .venv
.venv\Scripts\activate

comando instalação flask:
python -m pip install Flask
e para verificar
python -m pip show flask

executar servidor flask:
python -m flask --app app run --debug
