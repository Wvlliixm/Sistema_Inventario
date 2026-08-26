from django.db import models
from django.contrib.auth.models import User

# CLIENTE
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


# LOCAL
class Local(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=255, blank=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


# USUARIO EXTENDIDO
class Usuario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)

    ROL_CHOICES = (
        ('admin', 'Admin'),
        ('vendedor', 'Vendedor'),
    )
    rol = models.CharField(max_length=20, choices=ROL_CHOICES)

    local = models.ForeignKey(Local, null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return self.user.username