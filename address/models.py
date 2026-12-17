from django.db import models


class Address(models.Model):

    cep = models.CharField(
        max_length=50,
        null=False,
        blank=False,
    )

    street = models.CharField(
        max_length=50,
        null=False,
        blank=False,
        unique=True
    )

    city = models.CharField(
        max_length=20,
        null=False,
        blank=False
    )

    federation = models.CharField(
        max_length=20,
        null=False,
        blank=False
    )

    country = models.CharField(
        max_length=20,
        null=False,
        blank=False
    )

    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f'Rua: {self.street} - Cidade: {self.city}, {self.federation.upper()} - {self.country.upper()}, CEP: {self.cep}'

    class Meta:
        db_table = 'tb_address'
        verbose_name = 'address'
        verbose_name_plural = 'addresses'
