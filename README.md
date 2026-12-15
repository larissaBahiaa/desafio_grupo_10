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
- MySQL 8.0
- Docker e Docker Compose

## Como Instalar e Rodar
1. Clone o repositório e entre na pasta do projeto:
   `git clone https://github.com/larissaBahiaa/desafio_grupo_10.git`
   `cd desafio_grupo_10`

2. Crie o arquivo `.env` a partir do `.env.example` e ajuste as senhas (nunca suba o `.env` nem coloque senhas reais no README):
   - Windows (PowerShell / CMD):
     `copy .env.example .env`
   - Linux / macOS:
     `cp .env.example .env`

3. Suba o banco de dados MySQL com Docker Compose e aguarde ficar `healthy`:
   `docker compose up -d`

4. Crie e ative o ambiente virtual (`venv`):
   - Windows:
     `python -m venv venv`
     `venv\Scripts\activate`
   - Linux / macOS:
     `python3 -m venv venv`
     `source venv/bin/activate`

5. Instale as dependências:
   `pip install -r requirements.txt`

6. Aplique as migrações no banco de dados:
   `python manage.py migrate`

7. Crie um superusuário para acesso ao painel `/admin/`:
   `python manage.py createsuperuser`

8. Inicie o servidor local:
   `python manage.py runserver`

A API estará disponível em `http://127.0.0.1:8000/api/` e o painel administrativo em `http://127.0.0.1:8000/admin/`.

## Endpoints da API

| Verbo | Rota | Descrição | Status de Sucesso / Erro |
| :--- | :--- | :--- | :--- |
| GET / POST | `/api/turmas/` | Lista ou cadastra uma nova turma | 200 OK / 201 Created / 400 |
| GET / PUT / PATCH / DELETE | `/api/turmas/{id}/` | Detalha, atualiza ou remove uma turma (bloqueia se houver alunos vinculados) | 200 / 204 / 404 / 409 Conflict |
| GET / POST | `/api/alunos/` | Lista (suporta filtro `?turma=<id>`) ou cadastra um novo aluno | 200 OK / 201 Created / 400 |
| GET / PUT / PATCH / DELETE | `/api/alunos/{id}/` | Detalha, atualiza ou remove um aluno (bloqueia se houver boletins vinculados) | 200 / 204 / 404 / 409 Conflict |
| GET / POST | `/api/disciplinas/` | Lista ou cadastra uma nova disciplina | 200 OK / 201 Created / 400 |
| GET / PUT / PATCH / DELETE | `/api/disciplinas/{id}/` | Detalha, atualiza ou remove uma disciplina (bloqueia se houver boletins vinculados) | 200 / 204 / 404 / 409 Conflict |
| GET / POST | `/api/boletins/` | Lista (suporta `?aluno=<id>`, `?disciplina=<id>` e `?situacao=`) ou cria um boletim | 200 OK / 201 Created / 400 |
| GET / PUT / PATCH / DELETE | `/api/boletins/{id}/` | Detalha, atualiza ou remove um boletim específico pelo ID | 200 / 204 / 400 / 404 |
| POST | `/api/boletins/{id}/fechar/` | Calcula a média, verifica faltas e fecha o boletim | 200 OK / 409 Conflict / 404 |
| GET | `/api/boletins/resumo/` | Rota auxiliar que retorna o resumo/total de boletins | 200 OK / 405 Method Not Allowed |

## Exemplos de Requisição e Resposta (JSON)

### 1. Criar Boletim — `POST /api/boletins/`
**Requisição:**
```json
{
  "aluno_nome": "Joao Silva",
  "disciplina": "Matematica",
  "nota1": 8.0,
  "nota2": 7.0,
  "faltas": 4
}
Resposta (201 Created):

JSON
{
  "id": 1,
  "aluno_nome": "Joao Silva",
  "disciplina": "Matematica",
  "nota1": 8.0,
  "nota2": 7.0,
  "faltas": 4,
  "situacao": "cursando",
  "data_criacao": "2026-12-03T11:00:00-03:00"
}
Exemplo de erro de validação (400 Bad Request):

JSON
{
  "nota1": [
    "A nota deve estar entre 0 e 10."
  ]
}
2. Listar Boletins (com filtros) — GET /api/boletins/
Exemplo de URL com filtro: GET /api/boletins/?disciplina=Matematica&situacao=cursando

Resposta (200 OK):

JSON
[
  {
    "id": 1,
    "aluno_nome": "Joao Silva",
    "disciplina": "Matematica",
    "nota1": 8.0,
    "nota2": 7.0,
    "faltas": 4,
    "situacao": "cursando",
    "data_criacao": "2026-12-03T11:00:00-03:00"
  }
]
3. Detalhar Boletim — GET /api/boletins/1/
Resposta (200 OK):

JSON
{
  "id": 1,
  "aluno_nome": "Joao Silva",
  "disciplina": "Matematica",
  "nota1": 8.0,
  "nota2": 7.0,
  "faltas": 4,
  "situacao": "cursando",
  "data_criacao": "2026-12-03T11:00:00-03:00"
}
Resposta para ID inexistente (404 Not Found):

JSON
{
  "detail": "Não encontrado."
}
4. Substituir Boletim — PUT /api/boletins/1/
Requisição:

JSON
{
  "aluno_nome": "Joao Silva",
  "disciplina": "Matematica",
  "nota1": 6.5,
  "nota2": 7.5,
  "faltas": 6
}
Resposta (200 OK):

JSON
{
  "id": 1,
  "aluno_nome": "Joao Silva",
  "disciplina": "Matematica",
  "nota1": 6.5,
  "nota2": 7.5,
  "faltas": 6,
  "situacao": "cursando",
  "data_criacao": "2026-12-03T11:00:00-03:00"
}
5. Atualizar Parcialmente — PATCH /api/boletins/1/
Requisição:

JSON
{
  "faltas": 5
}
Resposta (200 OK):

JSON
{
  "id": 1,
  "aluno_nome": "Joao Silva",
  "disciplina": "Matematica",
  "nota1": 6.5,
  "nota2": 7.5,
  "faltas": 5,
  "situacao": "cursando",
  "data_criacao": "2026-12-03T11:00:00-03:00"
}
6. Fechar Boletim (Regra de Negócio) — POST /api/boletins/1/fechar/
Requisição: sem corpo JSON.

Resposta (200 OK):

JSON
{
  "id": 1,
  "media": 7.0,
  "situacao": "aprovado"
}
Resposta ao tentar fechar novamente (409 Conflict):

JSON
{
  "erro": "Boletim já fechado."
}
7. Rota Auxiliar — GET /api/boletins/resumo/
Resposta (200 OK):

JSON
{
  "total_boletins": 1
}
8. Remover Boletim — DELETE /api/boletins/1/
Resposta: 204 No Content (sem corpo na resposta).
```
## Testes e Coleção de Requisições

- A coleção de requisições exportada (Postman / Insomnia / Thunder Client) está disponível neste repositório em:
  `docs/requisicoes/Testes api Desafio Trilhas.postman_collection.json`
- Os prints de validação e testes dos endpoints encontram-se na pasta `docs/evidencias/` (`QL-001` a `QL-018`).


## Modelagem do Banco de Dados — Grupo 10

### Diagrama ER

```mermaid
erDiagram
    TURMA {
        bigint id PK
        varchar nome
        varchar serie
        int ano_letivo
        varchar turno
    }
    ALUNO {
        bigint id PK
        bigint turma_id FK
        varchar nome
        varchar matricula
        date data_nascimento
        bool ativo
    }
    DISCIPLINA {
        bigint id PK
        varchar nome
        varchar codigo
        int carga_horaria
        text ementa
    }
    BOLETIM {
        bigint id PK
        bigint aluno_id FK
        bigint disciplina_id FK
        float nota1
        float nota2
        int faltas
        varchar situacao
        datetime data_criacao
    }
    TURMA ||--o{ ALUNO : "possui (PROTECT)"
    ALUNO ||--o{ BOLETIM : "tem (PROTECT)"
    DISCIPLINA ||--o{ BOLETIM : "compoe (PROTECT)"
```

### Evidências no DBeaver

* ![Tabelas no DBeaver](docs/dbeaver_tabelas.png)
* ![Diagrama ER no DBeaver](docs/dbeaver_diagrama.png)

### Entidades e Regras de Integridade

| Entidade | Campos Principais | Relacionamento (`on_delete`) | Unicidade (`UNIQUE`) | Motivo da Regra |
| :--- | :--- | :--- | :--- | :--- |
| `Turma` | `id`, `nome`, `serie`, `ano_letivo`, `turno` | Recebe `alunos` (`Aluno.turma`) | `(nome, ano_letivo)` | Evita duas turmas iguais no mesmo ano |
| `Aluno` | `id`, `turma`, `nome`, `matricula`, `data_nascimento`, `ativo` | `turma` -> `Turma` (`PROTECT`) | `matricula` | Garantir matricula unica e proteger turma com alunos |
| `Disciplina` | `id`, `nome`, `codigo`, `carga_horaria`, `ementa` | Recebe `boletins` (`Boletim.disciplina`) | `codigo` | Evita codigo repetido para disciplinas |
| `Boletim` | `id`, `aluno`, `disciplina`, `nota1`, `nota2`, `faltas`, `situacao`, `data_criacao` | `aluno` -> `Aluno` (`PROTECT`), `disciplina` -> `Disciplina` (`PROTECT`) | `(aluno, disciplina)` | Evita boletim duplicado e preserva historico |