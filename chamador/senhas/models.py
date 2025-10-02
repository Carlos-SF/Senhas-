from django.db import models

class Senha(models.Model):
    COR_CHOICES = [
        ('branca', 'Branca'),
        ('amarela', 'Amarela'),
        ('rosa', 'Rosa'),
    ]

    numero = models.IntegerField()
    paciente = models.CharField(max_length=100)
    cor = models.CharField(max_length=10, choices=COR_CHOICES, default='branca')
    criada_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.numero} - {self.cliente} ({self.cor})"
