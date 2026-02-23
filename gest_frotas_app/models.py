from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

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
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    departamento = models.CharField(max_length=100)
   

    def __str__(self):
        return self.user.username


# ------------------------
# MOTORISTA
# ------------------------
class Motorista(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    cnh = models.CharField(max_length=20, unique=True)
    validade_cnh = models.DateField()

    def __str__(self):
        return self.user.username


# ------------------------
# VEÍCULO
# ------------------------
class Veiculo(models.Model):
    placa = models.CharField(max_length=20, unique=True)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    ano = models.IntegerField()
    quilometragem = models.PositiveIntegerField()
    ultima_manutencao = models.DateField()
    proxima_manutencao = models.DateField()

    def alerta_manutencao(self):
        return timezone.now().date() >= self.proxima_manutencao

    def __str__(self):
        return f"{self.placa} - {self.marca} {self.modelo}"


# ------------------------
# ROTA / VIAGEM
# ------------------------
class Rota(models.Model):
    origem = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)
    distancia_km = models.DecimalField(max_digits=6, decimal_places=2)
    tempo_estimado = models.DurationField()

    def __str__(self):
        return f"{self.origem} → {self.destino}"


class Viagem(models.Model):
    veiculo = models.ForeignKey(Veiculo, on_delete=models.CASCADE)
    motorista = models.ForeignKey(Motorista, on_delete=models.CASCADE)
    rota = models.ForeignKey(Rota, on_delete=models.CASCADE)
    data_partida = models.DateTimeField()
    data_chegada = models.DateTimeField(null=True, blank=True)
    status = models.CharField(
        max_length=20,
        choices=[("planejada", "Planejada"),
                 ("em_andamento", "Em andamento"),
                 ("concluida", "Concluída"),
                 ("cancelada", "Cancelada")]
    )

    def __str__(self):
        return f"Viagem {self.id} - {self.veiculo.placa}"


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

