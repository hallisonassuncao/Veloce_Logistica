from django.contrib import admin
from .models import Motorista, Veiculo, Telemetria, PredicaoManutencao, OrdemServico

admin.site.register(Motorista)
admin.site.register(Veiculo)
admin.site.register(Telemetria)
admin.site.register(PredicaoManutencao)
admin.site.register(OrdemServico)
