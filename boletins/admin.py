from django.contrib import admin
from .models import Aluno, Boletim, Disciplina, Turma


@admin.register(Turma)
class TurmaAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "serie", "ano_letivo", "turno")
    list_filter = ("ano_letivo", "turno", "serie")
    search_fields = ("nome", "serie")


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ("id", "matricula", "nome", "turma", "data_nascimento", "ativo")
    list_filter = ("ativo", "turma")
    search_fields = ("nome", "matricula")


@admin.register(Disciplina)
class DisciplinaAdmin(admin.ModelAdmin):
    list_display = ("id", "codigo", "nome", "carga_horaria")
    list_filter = ("carga_horaria",)
    search_fields = ("codigo", "nome")


@admin.register(Boletim)
class BoletimAdmin(admin.ModelAdmin):
    list_display = ("id", "aluno", "disciplina", "situacao", "faltas")
    list_filter = ("situacao", "disciplina", "aluno__turma")
    search_fields = (
        "aluno__nome",
        "aluno__matricula",
        "disciplina__nome",
        "disciplina__codigo",
    )