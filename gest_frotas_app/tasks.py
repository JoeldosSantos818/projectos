from celery import shared_task
from django.utils import timezone
from .utils import coletar_estatisticas, gerar_relatorio, enviar_relatorio

@shared_task
def gerar_e_enviar_relatorio(tipo="mensal"):
    dados = coletar_estatisticas(tipo)
    periodo = timezone.now().strftime("%B %Y") if tipo == "mensal" else timezone.now().strftime("%Y")
    relatorio = gerar_relatorio(tipo, periodo, dados)
    enviar_relatorio(relatorio, "admin@empresa.com")
