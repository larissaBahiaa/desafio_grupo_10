from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse

from .models import Turma, Aluno, Disciplina

class BoletimAPITests(APITestCase):

    def setUp(self):
        self.dados = {
            "aluno_nome": "João Silva",
            "disciplina": "Matemática",
            "nota1": 8.0,
            "nota2": 7.0,
            "faltas": 10
        }

        self.url = reverse('boletim-list')

    # TESTE 1 - Cadastrar boletim
    def test_criar_boletim(self):
        resposta = self.client.post(
            self.url,
            self.dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_201_CREATED
        )

    # TESTE 2 - Listar boletins
    def test_listar_boletins(self):
        Boletim.objects.create(**self.dados)

        resposta = self.client.get(self.url)

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

    # TESTE 3 - Consultar boletim específico
    def test_consultar_boletim(self):
        boletim = Boletim.objects.create(**self.dados)

        url = reverse(
            'boletim-detail',
            args=[boletim.id]
        )

        resposta = self.client.get(url)

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

    # TESTE 4 - Filtrar por disciplina
    def test_filtrar_disciplina(self):
        Boletim.objects.create(**self.dados)

        resposta = self.client.get(
            self.url,
            {'disciplina': 'Matemática'}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

    # TESTE 5 - Filtrar por situação
    def test_filtrar_situacao(self):
        Boletim.objects.create(**self.dados)

        resposta = self.client.get(
            self.url,
            {'situacao': 'cursando'}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

    # TESTE 6 - Impedir nota acima de 10
    def test_nota_acima_de_10(self):
        dados = self.dados.copy()
        dados['nota1'] = 11

        resposta = self.client.post(
            self.url,
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    # TESTE 7 - Impedir nota negativa
    def test_nota_negativa(self):
        dados = self.dados.copy()
        dados['nota1'] = -1

        resposta = self.client.post(
            self.url,
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    # TESTE 8 - Impedir faltas negativas
    def test_faltas_negativas(self):
        dados = self.dados.copy()
        dados['faltas'] = -5

        resposta = self.client.post(
            self.url,
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    # TESTE 9 - Fechar boletim com aprovação
    def test_fechar_boletim_aprovado(self):
        boletim = Boletim.objects.create(
            **self.dados
        )

        url = reverse(
            'boletim-fechar',
            args=[boletim.id]
        )

        resposta = self.client.post(url)

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        boletim.refresh_from_db()

        self.assertEqual(
            boletim.situacao,
            'aprovado'
        )

    # TESTE 10 - Fechar boletim com reprovação
    def test_fechar_boletim_reprovado(self):
        dados = self.dados.copy()
        dados['nota1'] = 4
        dados['nota2'] = 5

        boletim = Boletim.objects.create(**dados)

        url = reverse(
            'boletim-fechar',
            args=[boletim.id]
        )

        resposta = self.client.post(url)

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        boletim.refresh_from_db()

        self.assertEqual(
            boletim.situacao,
            'reprovado'
        )

    # TESTE 11 - Impedir fechamento de boletim já fechado
    def test_fechar_boletim_ja_fechado(self):
        boletim = Boletim.objects.create(**self.dados)

        boletim.situacao = 'aprovado'
        boletim.save()

        url = reverse(
            'boletim-fechar',
            args=[boletim.id]
        )

        resposta = self.client.post(url)

        self.assertEqual(
            resposta.status_code,
            status.HTTP_409_CONFLICT
        )

    # TESTE 12 - Excluir boletim
    def test_excluir_boletim(self):
        boletim = Boletim.objects.create(**self.dados)

        url = reverse(
            'boletim-detail',
            args=[boletim.id]
        )

        resposta = self.client.delete(url)

        self.assertEqual(
            resposta.status_code,
            status.HTTP_204_NO_CONTENT
        )

class CRUDEntrega2Tests(APITestCase):

    def setUp(self):
        self.turma = Turma.objects.create(
            nome="Turma A",
            serie="1º ano",
            ano_letivo=2026,
            turno="manha"
        )

        self.aluno = Aluno.objects.create(
            nome="João Silva",
            matricula="MAT001",
            data_nascimento="2005-05-10",
            ativo=True,
            turma=self.turma
        )

        self.disciplina = Disciplina.objects.create(
            nome="Matemática",
            codigo="MAT01",
            carga_horaria=80
        )
         # TESTE 13 - Listar turmas
    def test_listar_turmas(self):
        url = reverse("turma-list")
        resposta = self.client.get(url)

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        # TESTE 14 - Criar turma
    def test_criar_turma(self):
        url = reverse("turma-list")

        dados = {
            "nome": "Turma B",
            "serie": "2º ano",
            "ano_letivo": 2026,
            "turno": "tarde"
        }

        resposta = self.client.post(url, dados, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
         # TESTE 15 - Listar alunos
    def test_listar_alunos(self):
        url = reverse("aluno-list")
        resposta = self.client.get(url)

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
         # TESTE 16 - Criar aluno
    def test_criar_aluno(self):
        url = reverse("aluno-list")

        dados = {
            "nome": "Maria Souza",
            "matricula": "MAT002",
            "data_nascimento": "2006-03-15",
            "ativo": True,
            "turma": self.turma.id
        }

        resposta = self.client.post(url, dados, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
         # TESTE 17 - Listar disciplinas
    def test_listar_disciplinas(self):
        url = reverse("disciplina-list")
        resposta = self.client.get(url)

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
         # TESTE 18 - Criar disciplina
    def test_criar_disciplina(self):
        url = reverse("disciplina-list")

        dados = {
            "nome": "História",
            "codigo": "HIS01",
            "carga_horaria": 60,
            "ementa": "História geral"
        }

        resposta = self.client.post(url, dados, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)


class RelacionamentosEntregas2Tests(APITestCase):

    def setUp(self):
        self.turma = Turma.objects.create(
            nome="Turma A",
            serie="1º ano",
            ano_letivo=2026,
            turno="manha"
        )

        self.aluno = Aluno.objects.create(
            nome="João Silva",
            matricula="MAT001",
            data_nascimento="2005-05-10",
            ativo=True,
            turma=self.turma
        )

        self.disciplina = Disciplina.objects.create(
            nome="Matemática",
            codigo="MAT01",
            carga_horaria=80
        )

        self.boletim = Boletim.objects.create(
            aluno=self.aluno,
            disciplina=self.disciplina,
            nota1=8.0,
            nota2=7.0,
            faltas=10
        )

    # TESTE 19 - Filtrar boletim por aluno
    def test_filtrar_boletim_por_aluno(self):
        url = reverse("boletim-list")

        resposta = self.client.get(
            url,
            {"aluno": self.aluno.id}
        )

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data), 1)

    # TESTE 20 - Filtrar boletim por disciplina
    def test_filtrar_boletim_por_disciplina(self):
        url = reverse("boletim-list")

        resposta = self.client.get(
            url,
            {"disciplina": self.disciplina.id}
        )

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data), 1)

    # TESTE 21 - Filtrar boletim por turma
    def test_filtrar_boletim_por_turma(self):
        url = reverse("boletim-list")

        resposta = self.client.get(
            url,
            {"turma": self.turma.id}
        )

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data), 1)

    # TESTE 22 - Consultar alunos de uma turma
    def test_listar_alunos_da_turma(self):
        url = reverse("turma-alunos", args=[self.turma.id])

        resposta = self.client.get(url)

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data), 1)

    # TESTE 23 - Consultar boletins de um aluno
    def test_listar_boletins_do_aluno(self):
        url = reverse("aluno-boletins", args=[self.aluno.id])

        resposta = self.client.get(url)

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data), 1)

    # TESTE 24 - Consultar resumo da API
    def test_consultar_resumo(self):
        url = reverse("boletim-resumo")

        resposta = self.client.get(url)

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["total_boletins"], 1)
        self.assertEqual(resposta.data["total_alunos"], 1)
        self.assertEqual(resposta.data["total_turmas"], 1)
        self.assertEqual(resposta.data["total_disciplinas"], 1)

class ValidacoesEntregas2Tests(APITestCase):

    def setUp(self):
        self.turma = Turma.objects.create(
            nome="Turma A",
            serie="1º ano",
            ano_letivo=2026,
            turno="manha"
        )

        self.aluno = Aluno.objects.create(
            nome="João Silva",
            matricula="MAT001",
            data_nascimento="2005-05-10",
            ativo=True,
            turma=self.turma
        )

        self.disciplina = Disciplina.objects.create(
            nome="Matemática",
            codigo="MAT01",
            carga_horaria=80
        )

        self.boletim = Boletim.objects.create(
            aluno=self.aluno,
            disciplina=self.disciplina,
            nota1=8.0,
            nota2=7.0,
            faltas=10
        )

    # TESTE 25 - Impedir cadastro de aluno com turma inexistente
    def test_aluno_com_turma_inexistente(self):
        url = reverse("aluno-list")

        dados = {
            "nome": "Maria Souza",
            "matricula": "MAT002",
            "data_nascimento": "2006-03-15",
            "ativo": True,
            "turma": 99999
        }

        resposta = self.client.post(url, dados, format="json")

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    # TESTE 26 - Impedir cadastro de boletim com aluno inexistente
    def test_boletim_com_aluno_inexistente(self):
        url = reverse("boletim-list")

        dados = {
            "aluno": 99999,
            "disciplina": self.disciplina.id,
            "nota1": 8.0,
            "nota2": 7.0,
            "faltas": 10
        }

        resposta = self.client.post(url, dados, format="json")

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    # TESTE 27 - Impedir cadastro de boletim com disciplina inexistente
    def test_boletim_com_disciplina_inexistente(self):
        url = reverse("boletim-list")

        dados = {
            "aluno": self.aluno.id,
            "disciplina": 99999,
            "nota1": 8.0,
            "nota2": 7.0,
            "faltas": 10
        }

        resposta = self.client.post(url, dados, format="json")

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    # TESTE 28 - Impedir exclusão de turma com alunos
    def test_excluir_turma_com_alunos(self):
        url = reverse("turma-detail", args=[self.turma.id])

        resposta = self.client.delete(url)

        self.assertEqual(
            resposta.status_code,
            status.HTTP_409_CONFLICT
        )

    # TESTE 29 - Impedir exclusão de aluno com boletins
    def test_excluir_aluno_com_boletins(self):
        url = reverse("aluno-detail", args=[self.aluno.id])

        resposta = self.client.delete(url)

        self.assertEqual(
            resposta.status_code,
            status.HTTP_409_CONFLICT
        )

    # TESTE 30 - Impedir exclusão de disciplina com boletins
    def test_excluir_disciplina_com_boletins(self):
        url = reverse("disciplina-detail", args=[self.disciplina.id])

        resposta = self.client.delete(url)

        self.assertEqual(
            resposta.status_code,
            status.HTTP_409_CONFLICT
        )

    # TESTE 31 - Impedir edição de boletim fechado
    def test_editar_boletim_fechado(self):
        self.boletim.situacao = "aprovado"
        self.boletim.save()

        url = reverse("boletim-detail", args=[self.boletim.id])

        dados = {
            "nota1": 9.0,
            "nota2": 9.0,
            "faltas": 5
        }

        resposta = self.client.patch(
            url,
            dados,
            format="json"
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_409_CONFLICT
        )
