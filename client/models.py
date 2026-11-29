from django.db import models

class Client(models.Model):

    STATUS_CHOICES = [
        ('ativo', 'Ativo'),
        ('inativo', 'Inativo'),
    ]
    
    internal_code = models.CharField(
        max_length=100,
        unique=True
    )
    
    name = models.CharField(
        max_length=50,
        null=False,
        blank=False,
        unique=True
    )
    
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        null=True,
        blank=True,
        default='ativo'
    )

    create_at = models.DateTimeField(
        auto_now_add=True
    )

    update_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'tb_client'
        verbose_name = 'client'
        verbose_name_plural = 'clients'