from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse

from .models import Boletim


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

