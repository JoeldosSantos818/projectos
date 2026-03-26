from rest_framework import serializers
from .models import (
    User, Funcionario, Motorista, Veiculo,
    Rota, Viagem, Reclamacao, Relatorio
)

# ------------------------
# USER
# ------------------------
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "role", "telefone", "endereco"]


# ------------------------
# FUNCIONÁRIO
# ------------------------
class FuncionarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Funcionario
        fields = ["id", "user", "departamento", "telefone", "email", "password"]


# ------------------------
# MOTORISTA
# ------------------------
class MotoristaSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Motorista
        fields = ["id", "user", "cnh", "telefone", "email", "password"]


# ------------------------
# VEÍCULO
# ------------------------
class VeiculoSerializer(serializers.ModelSerializer):
    motorista = MotoristaSerializer(read_only=True)
    alerta_manutencao = serializers.SerializerMethodField()

    class Meta:
        model = Veiculo
        fields = [
            "id", "placa", "marca", "modelo", "ano",
            "quilometragem", "chassi", "numero_motor",
            "motorista", "alerta_manutencao"
        ]

    def get_alerta_manutencao(self, obj):
        return obj.alerta_manutencao()


# ------------------------
# ROTA
# ------------------------
class RotaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rota
        fields = ["id", "origem", "destino", "distancia_km", "tempo_estimado"]


# ------------------------
# VIAGEM
# ------------------------
class ViagemSerializer(serializers.ModelSerializer):
    veiculo = VeiculoSerializer(read_only=True)
    motorista = MotoristaSerializer(read_only=True)
    rota = RotaSerializer(read_only=True)

    class Meta:
        model = Viagem
        fields = [
            "id", "veiculo", "motorista", "rota",
            "data_partida", "data_chegada", "status"
        ]


# ------------------------
# RECLAMAÇÃO / SUGESTÃO
# ------------------------
class ReclamacaoSerializer(serializers.ModelSerializer):
    funcionario = FuncionarioSerializer(read_only=True)
    viagem = ViagemSerializer(read_only=True)

    class Meta:
        model = Reclamacao
        fields = [
            "id", "funcionario", "viagem",
            "descricao", "tipo", "data_registo", "status"
        ]


# ------------------------
# RELATÓRIO
# ------------------------
class RelatorioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Relatorio
        fields = ["id", "tipo", "periodo", "arquivo_pdf", "data_gerado", "enviado_email"]
