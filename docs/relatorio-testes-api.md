# Relatório de Testes da API de Boletins Escolares — Entrega 2

## 1. Objetivo

Realizar testes funcionais e automatizados na API de boletins escolares, verificando o funcionamento dos endpoints, a integridade das respostas, a validação dos dados, os relacionamentos entre entidades e o tratamento de informações inválidas.

## 2. Ferramentas utilizadas

- **Postman:** execução e validação das requisições HTTP.
- **Django REST Framework:** implementação e testes da API REST.
- **Python:** desenvolvimento dos testes automatizados.
- **Git e GitHub:** versionamento e organização do trabalho.

## 3. Testes funcionais realizados com Postman

Foram contempladas as seguintes funcionalidades:

### Boletins
- Listagem de boletins.
- Consulta de boletim por ID.
- Cadastro de novos boletins.
- Atualização completa (PUT) e parcial (PATCH).
- Exclusão de boletins.
- Filtragem por disciplina, situação, aluno e turma.
- Validação de notas e faltas.
- Consulta do resumo de boletins.
- Fechamento de boletins, incluindo aprovação e reprovação.

### Turmas
- Listagem de turmas.
- Cadastro de turmas.
- Filtragem por ano letivo, turno e série.
- Consulta dos alunos vinculados a uma turma.
- Validação de exclusão de turmas com alunos.

### Alunos
- Listagem de alunos.
- Cadastro de alunos.
- Filtragem por turma, matrícula e situação de atividade.
- Consulta dos boletins vinculados a um aluno.
- Validação de exclusão de alunos com boletins.

### Disciplinas
- Listagem de disciplinas.
- Cadastro de disciplinas.
- Filtragem por código.
- Validação de exclusão de disciplinas com boletins.

## 4. Testes automatizados

Os testes automatizados foram desenvolvidos no arquivo `boletins/tests.py`, utilizando o framework de testes do Django REST Framework.

### 4.1 Testes da Entrega 1

Foram implementados 12 testes automatizados, contemplando:

- Cadastro e listagem de boletins.
- Consulta de boletim específico.
- Filtragem por disciplina e situação.
- Validação de notas e faltas.
- Fechamento de boletins com aprovação e reprovação.
- Impedimento de fechamento de boletim já encerrado.
- Exclusão de boletins.

### 4.2 Testes da Entrega 2

Foram adicionados 19 novos cenários de testes, organizados em três grupos:

**CRUD de entidades:**
- Listagem e cadastro de turmas.
- Listagem e cadastro de alunos.
- Listagem e cadastro de disciplinas.

**Relacionamentos e filtros:**
- Filtragem de boletins por aluno, disciplina e turma.
- Consulta de alunos de uma turma.
- Consulta de boletins de um aluno.
- Consulta do resumo da API.

**Validações e exclusões protegidas:**
- Cadastro de aluno com turma inexistente.
- Cadastro de boletim com aluno inexistente.
- Cadastro de boletim com disciplina inexistente.
- Impedimento de exclusão de turma com alunos.
- Impedimento de exclusão de aluno com boletins.
- Impedimento de exclusão de disciplina com boletins.
- Impedimento de edição de boletim fechado.

### 4.3 Execução dos testes

Comando utilizado:

`python manage.py test boletins`

**Resultado da execução:**

- Total de testes esperados: 31.
- Testes executados: [preencher].
- Testes aprovados: [preencher].
- Testes com falha: [preencher].

Resultado final: [preencher após execução].

## 5. Resultados

Os resultados dos testes funcionais e automatizados serão registrados após a execução e validação das funcionalidades da Entrega 2.

Serão verificados os códigos de resposta HTTP, o comportamento dos endpoints, as regras de negócio e o tratamento de dados inválidos.

## 6. Organização dos arquivos

- `boletins/tests.py`: contém os testes automatizados das Entregas 1 e 2.
- `requisicoes/`: contém a coleção exportada do Postman.
- `evidencias/`: contém as capturas de tela das requisições e respectivas respostas.

## 7. Conclusão

A etapa de QA da API de Boletins Escolares foi ampliada na Entrega 2, incluindo testes para as entidades Turma, Aluno e Disciplina, além dos relacionamentos com os boletins.

Foram desenvolvidos cenários de testes para operações CRUD, filtros, validações, consultas relacionadas e exclusões protegidas.

A validação final será registrada após a execução dos testes automatizados e funcionais, contribuindo para verificar a qualidade e a confiabilidade da API.