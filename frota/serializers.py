from rest_framework import serializers
from .models import Motorista, Veiculo, Telemetria, PredicaoManutencao, OrdemServico

class MotoristaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Motorista
        fields = "__all__"

class VeiculoSerializer(serializers.ModelSerializer):
    motorista_nome = serializers.CharField(source="motorista.nome", read_only=True, default="Não atribuído")

    class Meta:
        model = Veiculo
        fields = "__all__"

class TelemetriaSerializer(serializers.ModelSerializer):
    veiculo_placa = serializers.CharField(source="veiculo.placa", read_only=True)
    veiculo_modelo = serializers.CharField(source="veiculo.modelo", read_only=True)

    class Meta:
        model = Telemetria
        fields = "__all__"

class PredicaoManutencaoSerializer(serializers.ModelSerializer):
    veiculo_placa = serializers.CharField(source="veiculo.placa", read_only=True)

    class Meta:
        model = PredicaoManutencao
        fields = "__all__"

class OrdemServicoSerializer(serializers.ModelSerializer):
    veiculo_placa = serializers.CharField(source="veiculo.placa", read_only=True)

    class Meta:
        model = OrdemServico
        fields = "__all__"
