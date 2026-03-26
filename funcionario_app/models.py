from django.db import models


class Funcionario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True, unique=True)
    nome = models.CharField(max_length=100, blank=True, null=True, unique=True)
    departamento = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20, blank=True, null=True,unique=True)  # <-- ajustado
    email = models.EmailField(blank=True, null=True, unique=True)  # <-- ajustado
    password = models.CharField(max_length=128, blank=True, null=True, unique=True)  # <-- ajustado


    def __str__(self):
        return self.nome.capitalize()
