from django.utils import timezone
from reportlab.pdfgen import canvas # pyright: ignore[reportMissingModuleSource]
import io
from django.core.files.base import ContentFile
from django.core.mail import EmailMessage
from .models import Viagem, Reclamacao, Veiculo, Relatorio

def coletar_estatisticas(tipo="mensal",):
    hoje = timezone.now().date()
    if tipo == "mensal":
        inicio = hoje.replace(day=1)
    elif tipo == "anual":
        inicio = hoje.replace(month=1, day=1)

    viagens = Viagem.objects.filter(data_partida__date__gte=inicio).count()
    reclamacoes = Reclamacao.objects.filter(data_registo__date__gte=inicio).count()
    manutencoes = Veiculo.objects.filter(proxima_manutencao__lte=hoje).count()

    return {"viagens": viagens, "reclamacoes": reclamacoes, "manutencoes": manutencoes}


def gerar_relatorio(tipo, periodo, dados):
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer)
    p.drawString(100, 800, f"Relatório {tipo} - {periodo}")
    p.drawString(100, 780, f"Total de viagens: {dados['viagens']}")
    p.drawString(100, 760, f"Total de reclamações: {dados['reclamacoes']}")
    p.drawString(100, 740, f"Veículos em manutenção: {dados['manutencoes']}")
    p.showPage()
    p.save()

    relatorio = Relatorio(tipo=tipo, periodo=periodo)
    relatorio.arquivo_pdf.save(f"relatorio_{tipo}_{periodo}.pdf", ContentFile(buffer.getvalue()))
    relatorio.save()
    buffer.close()
    return relatorio


def enviar_relatorio(relatorio, admin_email):
    email = EmailMessage(
        subject=f"Relatório {relatorio.tipo} - {relatorio.periodo}",
        body="Segue em anexo o relatório automático do sistema.",
        to=[admin_email],
    )
    email.attach(relatorio.arquivo_pdf.name, relatorio.arquivo_pdf.read(), "application/pdf")
    email.send()
    relatorio.enviado_email = True
    relatorio.save()
