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

comando ambiente virtual:
py -m venv .venv
.venv\Scripts\activate

comando instalação flask:
python -m pip install Flask
e para verificar
python -m pip show flask

executar servidor flask:
python -m flask --app app run --debug
