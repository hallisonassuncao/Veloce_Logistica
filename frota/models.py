from django.db import models

class Motorista(models.Model):
    nome = models.CharField(max_length=150)
    cnh = models.CharField(max_length=20, unique=True)
    telefone_whatsapp = models.CharField(max_length=20)
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nome} ({self.cnh})"


class Veiculo(models.Model):
    STATUS_CHOICES = [
        ("ATIVO", "Ativo"),
        ("EM_MANUTENCAO", "Em Manutenção"),
        ("INATIVO", "Inativo"),
    ]
    placa = models.CharField(max_length=10, unique=True)
    modelo = models.CharField(max_length=100)
    ano = models.IntegerField()
    quilometragem_atual = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="ATIVO")
    motorista = models.ForeignKey(Motorista, on_delete=models.SET_NULL, null=True, blank=True, related_name="veiculos")
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.placa} - {self.modelo}"


class Telemetria(models.Model):
    veiculo = models.ForeignKey(Veiculo, on_delete=models.CASCADE, related_name="telemetrias")
    temperatura_motor = models.DecimalField(max_digits=5, decimal_places=2)
    consumo_medio = models.DecimalField(max_digits=6, decimal_places=2)
    codigo_erro_obd = models.CharField(max_length=20, blank=True, null=True)
    quilometragem_registro = models.DecimalField(max_digits=12, decimal_places=2)
    registrado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Telemetria {self.veiculo.placa} ({self.registrado_em:%d/%m/%Y %H:%M})"


class PredicaoManutencao(models.Model):
    PRIORIDADE_CHOICES = [
        ("CRITICO", "Crítico"),
        ("MODERADO", "Moderado"),
        ("PREVENTIVO", "Preventivo"),
    ]
    veiculo = models.ForeignKey(Veiculo, on_delete=models.CASCADE, related_name="predicoes")
    telemetria = models.ForeignKey(Telemetria, on_delete=models.SET_NULL, null=True, related_name="predicoes")
    componente_risco = models.CharField(max_length=100)
    probabilidade_falha = models.DecimalField(max_digits=5, decimal_places=2)
    prioridade = models.CharField(max_length=20, choices=PRIORIDADE_CHOICES)
    prazo_estimado_dias = models.IntegerField()
    recomendacao = models.TextField()
    payload_resposta = models.JSONField(default=dict)
    processado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.veiculo.placa} - {self.componente_risco} ({self.prioridade})"


class OrdemServico(models.Model):
    STATUS_CHOICES = [
        ("ABERTA", "Aberta"),
        ("EM_ANDAMENTO", "Em Andamento"),
        ("CONCLUIDA", "Concluída"),
    ]
    veiculo = models.ForeignKey(Veiculo, on_delete=models.CASCADE, related_name="ordens_servico")
    predicao = models.ForeignKey(PredicaoManutencao, on_delete=models.SET_NULL, null=True, blank=True, related_name="ordens_servico")
    descricao = models.TextField()
    prioridade = models.CharField(max_length=20)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="ABERTA")
    notificado_whatsapp = models.BooleanField(default=False)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"OS #{self.id} - {self.veiculo.placa} ({self.status})"
