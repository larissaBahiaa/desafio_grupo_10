from rest_framework import status, viewsets
from rest_framework.decorators import action, api_view
from rest_framework.response import Response

from .models import Boletim
from .serializers import BoletimSerializer


@api_view(["GET"])
def resumo(request):
    return Response({"total_boletins": Boletim.objects.count()})


class BoletimViewSet(viewsets.ModelViewSet):
    serializer_class = BoletimSerializer

    def get_queryset(self):
        queryset = Boletim.objects.order_by("aluno_nome", "pk")
        if self.action == "list":
            for campo in ("disciplina", "situacao"):
                valor = self.request.query_params.get(campo)
                if valor:
                    queryset = queryset.filter(**{campo: valor})
        return queryset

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
