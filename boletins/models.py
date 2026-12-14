from django.db import models


class TurnoChoices(models.TextChoices):
    MANHA = "manha", "Manhã"
    TARDE = "tarde", "Tarde"
    NOITE = "noite", "Noite"


class Turma(models.Model):
    nome = models.CharField(max_length=30)
    serie = models.CharField(max_length=20)
    ano_letivo = models.PositiveIntegerField()
    turno = models.CharField(max_length=10, choices=TurnoChoices.choices)

    class Meta:
        ordering = ["-ano_letivo", "serie", "nome"]
        constraints = [
            models.UniqueConstraint(
                fields=["nome", "ano_letivo"],
                name="unique_turma_nome_ano_letivo",
            )
        ]

    def __str__(self):
        return f"{self.nome} - {self.serie} ({self.ano_letivo})"


class Aluno(models.Model):
    turma = models.ForeignKey(
        Turma,
        on_delete=models.PROTECT,
        related_name="alunos",
    )
    nome = models.CharField(max_length=120)
    matricula = models.CharField(max_length=20, unique=True)
    data_nascimento = models.DateField()
    ativo = models.BooleanField(default=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return f"{self.matricula} - {self.nome}"


class Disciplina(models.Model):
    nome = models.CharField(max_length=80)
    codigo = models.CharField(max_length=10, unique=True)
    carga_horaria = models.PositiveIntegerField()
    ementa = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return f"{self.codigo} - {self.nome}"


class Boletim(models.Model):
    SITUACOES = [
        ("cursando", "Cursando"),
        ("aprovado", "Aprovado"),
        ("reprovado", "Reprovado"),
    ]

    aluno = models.ForeignKey(
        Aluno,
        on_delete=models.PROTECT,
        related_name="boletins",
    )
    disciplina = models.ForeignKey(
        Disciplina,
        on_delete=models.PROTECT,
        related_name="boletins",
    )
    nota1 = models.FloatField()
    nota2 = models.FloatField()
    faltas = models.IntegerField()
    situacao = models.CharField(
        max_length=20,
        choices=SITUACOES,
        default="cursando",
    )
    data_criacao = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["aluno__nome", "disciplina__nome"]
        constraints = [
            models.UniqueConstraint(
                fields=["aluno", "disciplina"],
                name="unique_boletim_aluno_disciplina",
            )
        ]

    def __str__(self):
        return f"{self.aluno.nome} - {self.disciplina.nome}"