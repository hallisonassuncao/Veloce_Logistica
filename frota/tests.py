from django.test import TestCase
from rest_framework.test import APIClient
from .models import Motorista, Veiculo, Telemetria, PredicaoManutencao, OrdemServico


class VeloceFluxoPreditivoTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.motorista = Motorista.objects.create(
            nome="Carlos Silva",
            cnh="12345678900",
            telefone_whatsapp="5561999999999",
        )
        self.veiculo = Veiculo.objects.create(
            placa="BRA2E19",
            modelo="Volvo FH 540",
            ano=2023,
            quilometragem_atual=185000.0,
            motorista=self.motorista,
        )
        self.telemetria = Telemetria.objects.create(
            veiculo=self.veiculo,
            temperatura_motor=104.5,
            consumo_medio=2.1,
            codigo_erro_obd="P0217",
            quilometragem_registro=185420.0,
        )

    def test_analise_preditiva_critica_gera_os_e_notifica(self):
        url = f"/api/v1/telemetrias/{self.telemetria.id}/analisar/"
        response = self.client.post(url)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(PredicaoManutencao.objects.count(), 1)
        self.assertEqual(OrdemServico.objects.count(), 1)

        os_obj = OrdemServico.objects.first()
        self.assertEqual(os_obj.prioridade, "CRITICO")
        self.assertTrue(os_obj.notificado_whatsapp)

    def test_dashboard_resumo(self):
        response = self.client.get("/api/v1/dashboard/resumo/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["veiculos"], 1)
