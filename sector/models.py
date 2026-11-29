from django.db import models
from client.models import Client


# colaborador
class Sector(models.Model):
    name = models.CharField(
        max_length=50,
        null=False,
        blank=False,
        unique=True
    )

    # posto de trabalho (bancada, checkout)
    positon = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        unique=True
    )

    client = models.ForeignKey(
        Client,
        on_delete=models.PROTECT,
        related_name='clients',
        null=True,
        blank=True
    )

    
    isActive = models.BooleanField(default=True)
    create_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'tb_sector'
        verbose_name = 'sector'
        verbose_name_plural = 'sectors'
