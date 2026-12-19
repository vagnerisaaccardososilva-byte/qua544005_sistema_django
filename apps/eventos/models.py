from django.conf import settings
from django.db import models


class Evento(models.Model):
    CATEGORIAS = [
        ("tecnologia", "Tecnologia"),
        ("musica", "Música"),
        ("esporte", "Esporte"),
        ("educacao", "Educação"),
        ("cinema", "Cinema"),
        ("outros", "Outros"),
    ]

    codigo_evento = models.AutoField(primary_key=True)
    nome = models.CharField(null=False, blank=False)
    local = models.CharField(null=False, blank=False)
    data_evento = models.DateField(null=False, blank=False)
    horario = models.TimeField(null=False, blank=False)
    categoria = models.CharField(max_length=20, choices=CATEGORIAS, default="outros")

    def __str__(self):
        return self.nome


class Inscricao(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="inscricoes")
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name="inscricoes")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("usuario", "evento")

    def __str__(self):
        return f"{self.usuario} → {self.evento}"