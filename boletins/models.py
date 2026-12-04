from django.db import models


class Boletim(models.Model):
 
    SITUACOES = [
        ('cursando', 'Cursando'),
        ('aprovado', 'Aprovado'),
        ('reprovado', 'Reprovado'),
    ]

    aluno_nome = models.CharField(max_length=100)
    disciplina = models.CharField(max_length=100)
    nota1 = models.FloatField()
    nota2 = models.FloatField()
    faltas = models.IntegerField()

    situacao = models.CharField(
        max_length=20,
        choices=SITUACOES,
        default='cursando'
    )

    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.aluno_nome

    class Meta:
        ordering = ['aluno_nome']