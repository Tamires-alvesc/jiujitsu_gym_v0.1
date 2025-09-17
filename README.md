# jiujitsu_gym_v0.1
# Jiujitsu Gym API

Este projeto é uma API para gerenciamento de alunos de uma academia de Jiu-Jitsu, desenvolvida com FastAPI e SQLite.

## Funcionalidades

- Listar todos os alunos
- Consultar aluno por ID
- Adicionar novo aluno
- Atualizar dados de aluno
- Deletar aluno

## Estrutura do Projeto

- `main.py`: API principal com rotas para CRUD de alunos
- `queries_tabela.py`: Funções para manipulação do banco de dados SQLite
- `gym.db`: Banco de dados SQLite
- `requirements.txt`: Dependências do projeto

## Instalação

1. Clone o repositório
2. Crie e ative um ambiente virtual (opcional)
3. Instale as dependências:
	```bash
	pip install -r requirements.txt
	```
4. Execute a API:
	```bash
	uvicorn main:app --reload
	```

## Endpoints

- `GET /listar_alunos`: Lista todos os alunos
- `GET /listar_aluno/{aluno_id}`: Consulta aluno por ID
- `POST /adicionar_aluno`: Adiciona novo aluno (parâmetros: nome, faixa, idade, plano)
- `PUT /atualizar_aluno/{aluno_id}`: Atualiza dados do aluno
- `DELETE /deletar_aluno/{aluno_id}`: Remove aluno

## Observações

- As faixas válidas são: Branca, Azul, Roxa, Marrom, Preta
- Os planos válidos são: Mensal, Trimestral, Anual, Semestral, Bolsa
- Idade permitida: entre 4 e 100 anos

## Autor

Tamires Alves

