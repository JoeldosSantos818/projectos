from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from django.conf import settings
from django.core.exceptions import ValidationError

# ------------------------
# USER MODEL EXTENDIDO
# ------------------------
class User(AbstractUser):
    ROLES = [
        ("admin" , "Administrador"),
        ("funcionario", "Funcionário"),
        ("motorista", "Motorista"),
    ]
    role = models.CharField(max_length=20, choices=ROLES, default="funcionario")

    # Informações adicionais
    telefone = models.CharField(max_length=20, blank=True, null=True)
    endereco = models.CharField(max_length=200, blank=True, null=True)

    def is_admin(self):
        return self.role == "admin"

    def is_funcionario(self):
        return self.role == "funcionario"

    def is_motorista(self):
        return self.role == "motorista"


# ------------------------
# FUNCIONÁRIO
# ------------------------
class Funcionario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True, unique=True)
    nome = models.CharField(max_length=100, blank=True, null=True, unique=True)
    departamento = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20, blank=True, null=True,unique=True)  # <-- ajustado
    email = models.EmailField(blank=True, null=True, unique=True)  # <-- ajustado
    password = models.CharField(max_length=128, blank=True, null=True, unique=True)  # <-- ajustado


    def __str__(self):
        return self.nome.capitalize()



# ------------------------
# MOTORISTA
# ------------------------
class Motorista(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True, unique=True)
    nome = models.CharField(max_length=100, blank=True, null=True, unique=True)
    cnh = models.CharField(max_length=20, unique=True)
    telefone = models.CharField(max_length=20, unique=True)
    email = models.EmailField(blank=True, null=True, unique=True)
    password = models.CharField(max_length=128, unique=True)




    def __str__(self):
        return self.nome.capitalize()


# ------------------------
# VEÍCULO
# ------------------------

class Veiculo(models.Model):
    placa = models.CharField(max_length=20, unique=True)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    ano = models.IntegerField()
    quilometragem = models.PositiveIntegerField()
    chassi = models.CharField(max_length=50, unique=True)
    numero_motor = models.CharField(max_length=50, unique=True)

    motorista = models.OneToOneField("Motorista", on_delete=models.SET_NULL, null=True, blank=True)

    def clean(self):
        # Se já existe um veículo com este motorista, lança erro
        if self.motorista and Veiculo.objects.exclude(pk=self.pk).filter(motorista=self.motorista).exists():
            raise ValidationError({"motorista": "Este motorista já está associado a outro veículo."})

    def __str__(self):
        return f"{self.placa} - {self.marca} {self.modelo}"


# ------------------------
# ROTA / VIAGEM
# ------------------------
class Rota(models.Model):
    origem = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)
    distancia_km = models.DecimalField(max_digits=7, decimal_places=4, help_text="Distância em quilômetros")
    tempo_estimado = models.DurationField()

    def __str__(self):
        return f"{self.origem} → {self.destino}"


class Viagem(models.Model):
    veiculo = models.ForeignKey(Veiculo, on_delete=models.CASCADE)
    rota = models.ForeignKey(Rota, on_delete=models.CASCADE)
    hora_partida = models.TimeField(default="00:00:00")
    hora_chegada = models.TimeField(default="00:00:00")

    status = models.CharField(
        max_length=20,
        choices=[
            ("planejada", "Planejada"),
            ("em_andamento", "Em andamento"),
            ("concluida", "Concluída"),
            ("cancelada", "Cancelada"),
        ]
    )

    def clean(self):
        # Exemplo: impedir que o mesmo veículo seja usado em duas viagens "em andamento"
        if self.status == "em_andamento" and Viagem.objects.exclude(pk=self.pk).filter(veiculo=self.veiculo, status="em_andamento").exists():
            raise ValidationError({"veiculo": "Este veículo já está em uma viagem em andamento."})

    def __str__(self):
        return f"Viagem {self.id} - {self.veiculo.placa}"



# ------------------------
# RELATÓRIOS AUTOMÁTICOS
# ------------------------
class Relatorio(models.Model):
    TIPOS = [
        ("mensal", "Mensal"),
        ("anual", "Anual"),
    ]
    tipo = models.CharField(max_length=10, choices=TIPOS)
    periodo = models.CharField(max_length=20)  # Ex: "Janeiro 2026" ou "Ano 2025"
    arquivo_pdf = models.FileField(upload_to="relatorios/")
    data_gerado = models.DateTimeField(auto_now_add=True)
    enviado_email = models.BooleanField(default=False)

    def __str__(self):
        return f"Relatório {self.tipo} - {self.periodo}"


# ------------------------
# RECLAMAÇÕES / SUGESTÕES
# ------------------------
class Reclamacao(models.Model):
    funcionario = models.ForeignKey(Funcionario, on_delete=models.CASCADE)
    viagem = models.ForeignKey(Viagem, on_delete=models.SET_NULL, null=True, blank=True)
    descricao = models.TextField()
    tipo = models.CharField(
        max_length=20,
        choices=[("reclamacao", "Reclamação"),
                 ("sugestao", "Sugestão")]
    )
    data_registo = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=[("pendente", "Pendente"),
                 ("em_analise", "Em análise"),
                 ("resolvida", "Resolvida")]
    )

    def __str__(self):
        return f"{self.tipo.capitalize()} {self.id} - {self.funcionario.user.username}"


# --------------
# mensagen interno
# ---------------

class Mensagem(models.Model):
    remetente = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="mensagens_enviadas"
    )
    destinatario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="mensagens_recebidas"
    )
    assunto = models.CharField(max_length=200)
    corpo = models.TextField()
    data_envio = models.DateTimeField(auto_now_add=True)
    lida = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.assunto} ({self.remetente} → {self.destinatario})"
