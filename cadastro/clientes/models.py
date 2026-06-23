from django.db import models

# Create your models here.
class Endereco(models.Model):
    cep = models.CharField(max_length=9, null=False, blank=False)
    rua = models.CharField(max_length=100, null=False, blank=False)
    bairro = models.CharField(max_length=100, null=False, blank=False)
    cidade = models.CharField(max_length=100, null=False, blank=False)
    estado = models.CharField(max_length=2, null=False, blank=False)

class Cliente(models.Model):
    nome = models.CharField(max_length=100, null=False, blank=False)
    email = models.EmailField(unique=True, null=False, blank=False)
    endereco = models.OneToOneField(to=Endereco, on_delete=models.SET_NULL, null=True)