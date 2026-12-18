from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    MotoristaViewSet,
    VeiculoViewSet,
    TelemetriaViewSet,
    PredicaoManutencaoViewSet,
    OrdemServicoViewSet,
    dashboard_resumo,
)

router = DefaultRouter()
router.register(r"motoristas", MotoristaViewSet)
router.register(r"veiculos", VeiculoViewSet)
router.register(r"telemetrias", TelemetriaViewSet)
router.register(r"predicoes", PredicaoManutencaoViewSet)
router.register(r"ordens-servico", OrdemServicoViewSet)

urlpatterns = [
    path("dashboard/resumo/", dashboard_resumo, name="dashboard-resumo"),
    path("", include(router.urls)),
]
