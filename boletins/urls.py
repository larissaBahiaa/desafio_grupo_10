from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    AlunoViewSet,
    BoletimViewSet,
    DisciplinaViewSet,
    TurmaViewSet,
    resumo,
)

router = DefaultRouter()
router.register("turmas", TurmaViewSet, basename="turma")
router.register("alunos", AlunoViewSet, basename="aluno")
router.register("disciplinas", DisciplinaViewSet, basename="disciplina")
router.register("boletins", BoletimViewSet, basename="boletim")
urlpatterns = [
    path("boletins/resumo/", resumo, name="boletim-resumo"),
    *router.urls,
]
