# API de Boletins Escolares — Grupo 10 (Escola / Notas)

## Integrantes
- Larissa Bahia de Oliveira — Líder / Integrador
- Elivelton Ribeiro Lima — Modelagem
- Paulo Roberto Cabral Lobo Ferreira — API
- Antonio Sergio Nogueira de Sousa Junior  — Qualidade
- Alyson Guilherme dos Santos Silva — Documentação

## Descrição do Problema
A secretaria escolar precisa lançar as notas e faltas dos alunos por disciplina e acompanhar quem está cursando, aprovado ou reprovado. Esta API REST permite gerenciar os boletins, filtrar registros por disciplina ou situação e executar o fechamento automático, que calcula a média e define a aprovação (média >= 6 e faltas < 25), impedindo que um boletim já encerrado seja fechado novamente.

## Tecnologias Utilizadas
- Python 3
- Django
- Django REST Framework (DRF)
- SQLite

## Como Instalar e Rodar
1. Clone o repositório e entre na pasta do projeto:
   `git clone https://github.com/larissaBahiaa/desafio_grupo_10.git`
   `cd desafio_grupo_10`

2. Crie e ative o ambiente virtual (venv):
   * Windows: 
     `python -m venv venv`
     `venv\Scripts\activate`
   * Linux / macOS: 
     `python3 -m venv venv`
     `source venv/bin/activate`

3. Instale as dependências:
   `pip install -r requirements.txt`

4. Aplique as migrações do banco de dados:
   `python manage.py makemigrations`
   `python manage.py migrate`

5. Crie um superusuário para acesso ao painel `/admin/`:
   `python manage.py createsuperuser`

6. Inicie o servidor local:
   `python manage.py runserver`

A API estará disponível em `http://127.0.0.1:8000/api/boletins/` e o painel administrativo em `http://127.0.0.1:8000/admin/`.