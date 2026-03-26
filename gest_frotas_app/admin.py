from django.contrib import admin
from django.core.mail import send_mail
from django.conf import settings
from .models import Funcionario, Motorista, Veiculo, Rota, Viagem, Reclamacao, Relatorio
from .models import Mensagem, Funcionario, Motorista

admin.site.register(Funcionario)
admin.site.register(Motorista)
admin.site.register(Veiculo)
admin.site.register(Rota)
admin.site.register(Viagem)
admin.site.register(Reclamacao)
admin.site.register(Relatorio)

admin.site.site_header = "Gest Frotas - Admin"
admin.site.index_title = "Painel de Administração"
admin.site.site_base_title = "Ola, seja bem-vindo ao painel de administração do Gest Frotas!"
admin.site.site_service_url = "/admin/"
admin.site.site_url = "/admin/"




@admin.register(Mensagem)
class MensagemAdmin(admin.ModelAdmin):
    list_display = ("assunto", "remetente", "destinatario", "data_envio", "lida")

    def save_model(self, request, obj, form, change):
        # Se o admin escolher "Todos os Funcionários"
        if obj.destinatario is None:  
            funcionarios = Funcionario.objects.all()
            destinatario = [f.email for f in funcionarios if f.email]
            for f in funcionarios:
                Mensagem.objects.create(
                    remetente=request.user,
                    destinatario=f.user,  # assumindo que Funcionario está ligado ao User
                    assunto=obj.assunto,
                    corpo=obj.corpo
                )
        else:
            obj.remetente = request.user
            super().save_model(request, obj, form, change)

    
    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        # Se o admin escolher "Todos os Motoristas"
        if form.instance.destinatario is None:  
            motoristas = Motorista.objects.all()
            destinatario = [m.email for m in motoristas if m.email]
            for m in motoristas:
                Mensagem.objects.create(
                    remetente=request.user,
                    destinatario=m.user,  # assumindo que Motorista está ligado ao User
                    assunto=form.instance.assunto,
                    corpo=form.instance.corpo
                )
        else:
            form.instance.remetente = request.user
            form.instance.save()




