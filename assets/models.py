from django.db import models
from supplier.models import Supplier
from wharehouse.models import WhareHouse
from sector.models import Sector


class AssetType(models.Model):

    descriptionType = models.CharField(
        max_length=20,
        null=False,
        blank=False,
        unique=True
    )

    def __str__(self):
        return self.descriptionType
    
    class Meta:
        db_table = 'tb_asset_type'
        verbose_name = 'asset_type'
        verbose_name_plural = 'asset_types'

class Assets(models.Model):

    STATUS_CHOICES = [
        ('manutencao', 'Manutenção'),
        ('operacao', 'Operação'),
        ('estoque', 'Estoque'),
        ('desativado', 'Desativado'),
    ]

    NETWORK_CHOICES = [
        ('estatico', 'Estatico'),
        ('reservado', 'Reservado'),
        ('dhcp', 'DHCP'),
    ]
    
    GRATUITOS_LOAN = [
        ('sim', 'Sim'),
        ('nao', 'Não'),
    ]
    

    internal_code = models.CharField(
        max_length=100,
        unique=True
    )

    serial_number = models.CharField(
        max_length=150,
        unique=True
    )

    mac_address = models.CharField(
        null=True,
        max_length=100,
        unique=True,
        blank=True
    )

    network_config = models.CharField(
        max_length=10,
        choices=NETWORK_CHOICES,
        null=True,
        blank=True,
        default='dhcp'
    )

    ip = models.CharField(
        null=True,
        max_length=20,
        unique=True,
        blank=True
    )
    
    # comodato
    gratuitous_loan = models.CharField(
        max_length=10,
        choices=GRATUITOS_LOAN,
        null=True,
        blank=True,
        default='nao'
    )

    guarantee_days = models.CharField(
        max_length=20,
        null=True,
        blank=True
    )

    asset_model = models.CharField(
        max_length=20,
        null=True,
        blank=True
    )

    asset_tag = models.CharField(
        max_length=20,
        null=False,
        blank=False,
        unique=True
    )

    manufacturer = models.CharField(
        max_length=20,
        null=True,
        blank=True,
    )

    description = models.TextField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        null=True,
        blank=True,
        default='estoque'
    )

    supplier = models.ManyToManyField(
        Supplier,
        related_name='suppliers',
        blank=True,
        db_table='tb_assets_suppliers'
    )

    asset_type = models.ForeignKey(
        AssetType,
        on_delete=models.PROTECT,
        related_name='assets',
        null=True
    )


    wharehouse = models.ForeignKey(
        WhareHouse,
        on_delete=models.PROTECT,
        related_name='assets',
        null=True
    )

    sector = models.ForeignKey(
        Sector,
        on_delete=models.PROTECT,
        related_name='assets',
        null=True,
        blank=True
    )

    create_at = models.DateTimeField(
        auto_now_add=True
    )

    update_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"Ativo: {self.asset_type}/Patrimonio:{self.asset_tag}"

    class Meta:
        db_table = 'tb_assets'
        verbose_name = 'Asset'
        verbose_name_plural = 'Assets'
        ordering = ['internal_code']