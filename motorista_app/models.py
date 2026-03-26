from django.db import models



class Motorista(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True, unique=True)
    nome = models.CharField(max_length=100, blank=True, null=True, unique=True)
    cnh = models.CharField(max_length=20, unique=True)
    telefone = models.CharField(max_length=20, unique=True)
    email = models.EmailField(blank=True, null=True, unique=True)
    password = models.CharField(max_length=128, unique=True)

    
    def __str__(self):
        return self.nome.capitalize()
