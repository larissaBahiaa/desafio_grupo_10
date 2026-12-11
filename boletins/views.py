from django.core.exceptions import ValidationError as DjangoValidationError
from django.db.models import ProtectedError
from rest_framework import status, viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.decorators import action, api_view
from rest_framework.response import Response

from .models import Aluno, Boletim, Disciplina, Turma
from .serializers import (
    AlunoSerializer,
    BoletimSerializer,
    DisciplinaSerializer,
    TurmaSerializer,
)


VALORES_BOOLEANOS = {"true": True, "1": True, "false": False, "0": False}


def aplicar_filtros(queryset, params, filtros):
    """Aplica os filtros de ?campo=valor que vierem na URL.

    Valor que não combina com o campo (texto num id, por exemplo) vira 400.
    """
    for parametro, campo in filtros.items():
        valor = params.get(parametro)
        if not valor:
            continue
        if campo == "ativo":
            valor = VALORES_BOOLEANOS.get(valor.lower(), valor)
        try:
            queryset = queryset.filter(**{campo: valor})
        except (ValueError, DjangoValidationError):
            raise ValidationError({parametro: "Valor de filtro inválido."})
    return queryset


class ExclusaoProtegidaMixin:
    """Responde 409 em vez de erro 500 quando o registro tem dependentes (PROTECT)."""

    mensagem_protegido = "Este registro está em uso e não pode ser excluído."

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"erro": self.mensagem_protegido},
                status=status.HTTP_409_CONFLICT,
            )


@api_view(["GET"])
def resumo(request):
    return Response(
        {
            "total_boletins": Boletim.objects.count(),
            "total_alunos": Aluno.objects.count(),
            "total_turmas": Turma.objects.count(),
            "total_disciplinas": Disciplina.objects.count(),
        }
    )


class TurmaViewSet(ExclusaoProtegidaMixin, viewsets.ModelViewSet):
    serializer_class = TurmaSerializer
    mensagem_protegido = "A turma tem alunos e não pode ser excluída."

    def get_queryset(self):
        queryset = Turma.objects.order_by("-ano_letivo", "nome", "pk")
        if self.action == "list":
            queryset = aplicar_filtros(
                queryset,
                self.request.query_params,
                {"ano_letivo": "ano_letivo", "turno": "turno", "serie": "serie"},
            )
        return queryset

    @action(detail=True, methods=["get"])
    def alunos(self, request, pk=None):
        turma = self.get_object()
        alunos = Aluno.objects.filter(turma=turma).order_by("nome", "pk")
        return Response(AlunoSerializer(alunos, many=True).data)


class AlunoViewSet(ExclusaoProtegidaMixin, viewsets.ModelViewSet):
    serializer_class = AlunoSerializer
    mensagem_protegido = "O aluno tem boletins e não pode ser excluído."

    def get_queryset(self):
        queryset = Aluno.objects.select_related("turma").order_by("nome", "pk")
        if self.action == "list":
            queryset = aplicar_filtros(
                queryset,
                self.request.query_params,
                {"turma": "turma", "matricula": "matricula", "ativo": "ativo"},
            )
        return queryset

    @action(detail=True, methods=["get"])
    def boletins(self, request, pk=None):
        aluno = self.get_object()
        boletins = (
            Boletim.objects.filter(aluno=aluno)
            .select_related("aluno", "disciplina")
            .order_by("disciplina__nome", "pk")
        )
        return Response(BoletimSerializer(boletins, many=True).data)


class DisciplinaViewSet(ExclusaoProtegidaMixin, viewsets.ModelViewSet):
    serializer_class = DisciplinaSerializer
    mensagem_protegido = "A disciplina tem boletins e não pode ser excluída."

    def get_queryset(self):
        queryset = Disciplina.objects.order_by("nome", "pk")
        if self.action == "list":
            queryset = aplicar_filtros(
                queryset, self.request.query_params, {"codigo": "codigo"}
            )
        return queryset


class BoletimViewSet(viewsets.ModelViewSet):
    serializer_class = BoletimSerializer

    def get_queryset(self):
        queryset = Boletim.objects.select_related("aluno", "disciplina").order_by(
            "aluno__nome", "disciplina__nome", "pk"
        )
        if self.action == "list":
            queryset = aplicar_filtros(
                queryset,
                self.request.query_params,
                {
                    "aluno": "aluno",
                    "disciplina": "disciplina",
                    "turma": "aluno__turma",
                    "situacao": "situacao",
                },
            )
        return queryset

    def update(self, request, *args, **kwargs):
        # PUT e PATCH passam por aqui: boletim fechado não pode mais ser editado.
        boletim = self.get_object()
        if boletim.situacao != "cursando":
            return Response(
                {"erro": "Boletim já fechado não pode ser alterado."},
                status=status.HTTP_409_CONFLICT,
            )
        return super().update(request, *args, **kwargs)

    @action(detail=True, methods=["post"])
    def fechar(self, request, pk=None):
        boletim = self.get_object()
        queryset = self.get_queryset().filter(pk=boletim.pk)
        situacao_inicial = "cursando"

        if boletim.situacao != situacao_inicial:
            return Response(
                {"erro": "Boletim já fechado."},
                status=status.HTTP_409_CONFLICT,
            )

        media = (boletim.nota1 + boletim.nota2) / 2
        situacao = "aprovado" if media >= 6 and boletim.faltas < 25 else "reprovado"

        # Só grava se o boletim continuar com os mesmos dados usados no cálculo.
        alterados = queryset.filter(
            situacao=situacao_inicial,
            nota1=boletim.nota1,
            nota2=boletim.nota2,
            faltas=boletim.faltas,
        ).update(situacao=situacao)
        if not alterados:
            return Response(
                {"detail": "O boletim foi alterado ou fechado durante a operação."},
                status=status.HTTP_409_CONFLICT,
            )

        return Response({"id": boletim.pk, "media": media, "situacao": situacao})
