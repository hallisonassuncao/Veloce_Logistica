from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from .models import Motorista, Veiculo, Telemetria, PredicaoManutencao, OrdemServico
from .serializers import (
    MotoristaSerializer,
    VeiculoSerializer,
    TelemetriaSerializer,
    PredicaoManutencaoSerializer,
    OrdemServicoSerializer,
)
from .services.motor_preditivo import consultar_motor_preditivo
from .services.whatsapp import enviar_alerta_whatsapp


def dashboard_view(request):
    return render(request, "frota/dashboard.html")


@api_view(["GET"])
def dashboard_resumo(request):
    total_motoristas = Motorista.objects.count()
    total_veiculos = Veiculo.objects.count()
    veiculos_ativos = Veiculo.objects.filter(status="ATIVO").count()
    total_telemetrias = Telemetria.objects.count()
    total_predicoes = PredicaoManutencao.objects.count()
    predicoes_criticas = PredicaoManutencao.objects.filter(prioridade="CRITICO").count()
    predicoes_moderadas = PredicaoManutencao.objects.filter(prioridade="MODERADO").count()
    predicoes_preventivas = PredicaoManutencao.objects.filter(prioridade="PREVENTIVO").count()
    os_abertas = OrdemServico.objects.filter(status="ABERTA").count()
    os_andamento = OrdemServico.objects.filter(status="EM_ANDAMENTO").count()
    os_concluidas = OrdemServico.objects.filter(status="CONCLUIDA").count()

    return Response({
        "motoristas": total_motoristas,
        "veiculos": total_veiculos,
        "veiculos_ativos": veiculos_ativos,
        "telemetrias": total_telemetrias,
        "predicoes": {
            "total": total_predicoes,
            "criticas": predicoes_criticas,
            "moderadas": predicoes_moderadas,
            "preventivas": predicoes_preventivas,
        },
        "ordens_servico": {
            "abertas": os_abertas,
            "em_andamento": os_andamento,
            "concluidas": os_concluidas,
            "total": os_abertas + os_andamento + os_concluidas,
        },
    })


class MotoristaViewSet(viewsets.ModelViewSet):
    queryset = Motorista.objects.all().order_by("nome")
    serializer_class = MotoristaSerializer


class VeiculoViewSet(viewsets.ModelViewSet):
    queryset = Veiculo.objects.select_related("motorista").all().order_by("placa")
    serializer_class = VeiculoSerializer


class PredicaoManutencaoViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PredicaoManutencao.objects.select_related("veiculo").all().order_by("-processado_em")
    serializer_class = PredicaoManutencaoSerializer


class OrdemServicoViewSet(viewsets.ModelViewSet):
    queryset = OrdemServico.objects.select_related("veiculo").all().order_by("-criado_em")
    serializer_class = OrdemServicoSerializer

    @action(detail=True, methods=["patch"], url_path="status")
    def atualizar_status(self, request, pk=None):
        os_obj = self.get_object()
        novo_status = request.data.get("status")
        if novo_status not in ("ABERTA", "EM_ANDAMENTO", "CONCLUIDA"):
            return Response({"erro": "Status inválido."}, status=status.HTTP_400_BAD_REQUEST)
        os_obj.status = novo_status
        os_obj.save()
        return Response(OrdemServicoSerializer(os_obj).data)


class TelemetriaViewSet(viewsets.ModelViewSet):
    queryset = Telemetria.objects.select_related("veiculo").all().order_by("-registrado_em")
    serializer_class = TelemetriaSerializer

    @action(detail=True, methods=["post"], url_path="analisar")
    def analisar_predicao(self, request, pk=None):
        telemetria = self.get_object()
        veiculo = telemetria.veiculo

        resultado = consultar_motor_preditivo(veiculo, telemetria)

        predicao = PredicaoManutencao.objects.create(
            veiculo=veiculo,
            telemetria=telemetria,
            componente_risco=resultado["componente_risco"],
            probabilidade_falha=resultado["probabilidade_falha"],
            prioridade=resultado["prioridade"],
            prazo_estimado_dias=resultado["prazo_estimado_dias"],
            recomendacao=resultado["recomendacao"],
            payload_resposta=resultado,
        )

        os_criada = None
        if predicao.prioridade in ("CRITICO", "MODERADO"):
            notificado = False
            if resultado.get("notificar_whatsapp") and veiculo.motorista:
                msg = (
                    f"ALERTA [{predicao.prioridade}] - Veículo {veiculo.placa}: "
                    f"Risco de {predicao.probabilidade_falha}% em {predicao.componente_risco}. "
                    f"{predicao.recomendacao}"
                )
                notificado = enviar_alerta_whatsapp(veiculo.motorista.telefone_whatsapp, msg)

            os_criada = OrdemServico.objects.create(
                veiculo=veiculo,
                predicao=predicao,
                descricao=predicao.recomendacao,
                prioridade=predicao.prioridade,
                notificado_whatsapp=notificado,
            )

        return Response(
            {
                "predicao": PredicaoManutencaoSerializer(predicao).data,
                "ordem_servico_criada": OrdemServicoSerializer(os_criada).data if os_criada else None,
            },
            status=status.HTTP_201_CREATED,
        )
