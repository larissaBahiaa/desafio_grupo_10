from rest_framework import serializers

from .models import Boletim


class BoletimSerializer(serializers.ModelSerializer):
    class Meta:
        model = Boletim
        fields = (
            "id",
            "aluno_nome",
            "disciplina",
            "nota1",
            "nota2",
            "faltas",
            "situacao",
            "data_criacao",
        )
        read_only_fields = ("id", "situacao", "data_criacao")
        extra_kwargs = {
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
