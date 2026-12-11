from django.db import models
from address.models import Address
from sector.models import Sector

class WhareHouse(models.Model):

    # cnpj
    internalCode = models.CharField(
        max_length=20,
        null=False,
        blank=False,
        unique=True
    )
    businessName = models.CharField(
        max_length=50,
        null=False,
        blank=False,
        unique=True
    )
    
    address = models.ForeignKey(
        Address,
        on_delete=models.PROTECT,
        related_name='assets',
        null=True,
        blank=True
    )
    
    # sector = models.ManyToManyField(
    #     Sector,
    #     related_name='wharehouses',
    #     blank=True,
    # )

    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.businessName
    
    class Meta:
        db_table = 'tb_wharehouse'
        verbose_name = 'wharehouse'
        verbose_name_plural = 'wharehouses'
    