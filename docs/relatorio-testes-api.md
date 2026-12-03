# Relatório de Testes da API de Boletins Escolares

## 1. Objetivo

Foram realizados testes funcionais e automatizados na API de boletins escolares, com o objetivo de verificar o funcionamento dos endpoints, a integridade das respostas, a validação dos dados e o tratamento de informações inválidas.

## 2. Ferramentas utilizadas

- **Postman:** execução e validação das requisições HTTP.
- **Django REST Framework:** implementação e testes da API REST.
- **Python:** desenvolvimento dos testes automatizados.
- **Git e GitHub:** versionamento e organização do trabalho.

## 3. Testes funcionais realizados com Postman

Foram testadas as seguintes funcionalidades:

- Listagem de boletins.
- Consulta de boletim por ID.
- Cadastro de novos boletins.
- Atualização completa (PUT) e parcial (PATCH).
- Exclusão de boletins.
- Filtragem por disciplina e situação.
- Validação de notas e faltas.
- Consulta do resumo de boletins.
- Fechamento de boletins, incluindo aprovação, reprovação e tentativa de fechar novamente um boletim já encerrado.

## 4. Testes automatizados

Além dos testes realizados no Postman, foram implementados 12 testes automatizados no arquivo `boletins/tests.py`, utilizando o framework de testes do Django REST Framework.

Os testes contemplam:

- Cadastro de boletins.
- Listagem de boletins.
- Consulta de boletim específico.
- Filtragem por disciplina.
- Filtragem por situação.
- Validação de notas acima de 10.
- Validação de notas negativas.
- Validação de faltas negativas.
- Fechamento de boletim com aprovação.
- Fechamento de boletim com reprovação.
- Impedimento de fechamento de boletim já encerrado.
- Exclusão de boletins.

### 4.1 Execução dos testes

Os testes automatizados foram executados pelo terminal utilizando o comando:

`python manage.py test boletins`

**Resultado da execução:**

- Total de testes encontrados: 12.
- Testes executados: 12.
- Testes aprovados: 12.
- Testes com falha: 0.

Resultado final: **OK**.

## 5. Resultados

As requisições foram executadas pelo Postman e as respostas foram verificadas conforme os resultados esperados para cada operação.

Os testes também contemplaram situações de erro, como consulta de registros inexistentes, envio de dados inválidos e tentativa de executar uma operação não permitida.

Os testes automatizados foram executados com sucesso, sem apresentar falhas.

## 6. Organização dos arquivos

- `boletins/tests.py`: contém os testes automatizados da API.
- `requisicoes/`: contém a coleção exportada do Postman, utilizada para executar novamente os testes.
- `evidencias/`: contém as capturas de tela das requisições e respectivas respostas.

## 7. Conclusão

A etapa de testes da API de Boletins Escolares foi realizada por meio de testes funcionais no Postman e testes automatizados utilizando Django REST Framework.

Foram verificadas as principais operações de gerenciamento dos boletins, suas regras de negócio e o tratamento de dados inválidos.

Os 12 testes automatizados foram executados com sucesso, contribuindo para a verificação do funcionamento da API e para a qualidade do projeto.

As evidências e os arquivos de testes foram organizados para facilitar a consulta, a reprodução e a documentação das atividades realizadas.