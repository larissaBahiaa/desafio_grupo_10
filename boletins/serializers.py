from datetime import date

from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator, UniqueValidator

from .models import Aluno, Boletim, Disciplina, Turma


class TurmaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Turma
        fields = ("id", "nome", "serie", "ano_letivo", "turno")
        read_only_fields = ("id",)
        extra_kwargs = {
            "ano_letivo": {
                "error_messages": {
                    "invalid": "Informe o ano letivo como um número inteiro.",
                },
            },
            "turno": {
                "error_messages": {
                    "invalid_choice": "Turno inválido. Use manha, tarde ou noite.",
                },
            },
        }
        validators = [
            UniqueTogetherValidator(
                queryset=Turma.objects.all(),
                fields=("nome", "ano_letivo"),
                message="Já existe uma turma com este nome neste ano letivo.",
            )
        ]


class AlunoSerializer(serializers.ModelSerializer):
    turma_nome = serializers.CharField(source="turma.nome", read_only=True)

    class Meta:
        model = Aluno
        fields = (
            "id",
            "nome",
            "matricula",
            "data_nascimento",
            "ativo",
            "turma",
            "turma_nome",
        )
        read_only_fields = ("id",)
        extra_kwargs = {
            "matricula": {
                "validators": [
                    UniqueValidator(
                        queryset=Aluno.objects.all(),
                        message="Já existe um aluno com esta matrícula.",
                    )
                ],
            },
            "turma": {
                "error_messages": {
                    "does_not_exist": "Turma não encontrada.",
                    "incorrect_type": "Informe o id da turma.",
                },
            },
        }

    def validate_data_nascimento(self, valor):
        if valor > date.today():
            raise serializers.ValidationError(
                "A data de nascimento não pode estar no futuro."
            )
        return valor


class DisciplinaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Disciplina
        fields = ("id", "nome", "codigo", "carga_horaria", "ementa")
        read_only_fields = ("id",)
        extra_kwargs = {
            "codigo": {
                "validators": [
                    UniqueValidator(
                        queryset=Disciplina.objects.all(),
                        message="Já existe uma disciplina com este código.",
                    )
                ],
            },
            "carga_horaria": {
                "min_value": 1,
                "error_messages": {
                    "invalid": "Informe a carga horária como um número inteiro.",
                    "min_value": "A carga horária deve ser maior que zero.",
                },
            },
        }


class BoletimSerializer(serializers.ModelSerializer):
    aluno_nome = serializers.CharField(source="aluno.nome", read_only=True)
    disciplina_nome = serializers.CharField(source="disciplina.nome", read_only=True)

    class Meta:
        model = Boletim
        fields = (
            "id",
            "aluno",
            "aluno_nome",
            "disciplina",
            "disciplina_nome",
            "nota1",
            "nota2",
            "faltas",
            "situacao",
            "data_criacao",
        )
        read_only_fields = ("id", "situacao", "data_criacao")
        extra_kwargs = {
            "aluno": {
                "error_messages": {
                    "does_not_exist": "Aluno não encontrado.",
                    "incorrect_type": "Informe o id do aluno.",
                },
            },
            "disciplina": {
                "error_messages": {
                    "does_not_exist": "Disciplina não encontrada.",
                    "incorrect_type": "Informe o id da disciplina.",
                },
            },
            "nota1": {
                "min_value": 0,
                "max_value": 10,
                "error_messages": {
                    "invalid": "Informe uma nota numérica.",
                    "min_value": "A nota deve estar entre 0 e 10.",
                    "max_value": "A nota deve estar entre 0 e 10.",
                },
            },
            "nota2": {
                "min_value": 0,
                "max_value": 10,
                "error_messages": {
                    "invalid": "Informe uma nota numérica.",
                    "min_value": "A nota deve estar entre 0 e 10.",
                    "max_value": "A nota deve estar entre 0 e 10.",
                },
            },
            "faltas": {
                "min_value": 0,
                "error_messages": {
                    "invalid": "Informe a quantidade de faltas como um número inteiro.",
                    "min_value": "A quantidade de faltas não pode ser negativa.",
                },
            },
        }
        validators = [
            UniqueTogetherValidator(
                queryset=Boletim.objects.all(),
                fields=("aluno", "disciplina"),
                message="Este aluno já tem um boletim nesta disciplina.",
            )
        ]
