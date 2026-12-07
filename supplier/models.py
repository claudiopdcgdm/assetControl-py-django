from django.db import models

class Supplier(models.Model):

    internalCode = models.CharField(
        max_length=20,
        null=False,
        blank=False,
        unique=True
    )

    businessName = models.CharField(
        max_length=20,
        null=False,
        blank=False,
        unique=True
    )

    contactName = models.CharField(
        max_length=20,
        null=False,
        blank=False,
    )
    phone = models.CharField(
        max_length=20,
        null=False,
        blank=False,
    )    
    email = models.EmailField(
        max_length=20,
        null=False,
        blank=False,
    )

    SupportUrl = models.CharField(
        max_length=100,
        null=False,
        blank=False,
    )
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
            return self.businessName
    
    class Meta:
        db_table = 'tb_suppliers'
        verbose_name = 'supplier'
        verbose_name_plural = 'suppliers'
    