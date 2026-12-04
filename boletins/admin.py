from django.contrib import admin
from .models import Boletim


@admin.register(Boletim)
class BoletimAdmin(admin.ModelAdmin):

    list_display = (
        'aluno_nome',
        'disciplina',
        'situacao',
        'faltas'
    )

    list_filter = (
        'situacao',
        'disciplina'
    )

    search_fields = (
        'aluno_nome',
    )
    