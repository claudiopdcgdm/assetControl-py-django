from django.db import models
from assets.models import Assets

# colaborador
class Employee(models.Model):
    name = models.CharField(
        max_length=50,
        null=False,
        blank=False,
        unique=True
    )

    wmsUser = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        unique=True
    )

    foto = models.CharField(
        max_length=100,
        null=True,
        blank=True,
    )
    isActive = models.BooleanField(default=True)
    create_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'tb_employee'
        verbose_name = 'employee'
        verbose_name_plural = 'employees'
    
class ControlDevice(models.Model):

    OPERATION_CHOICES = [
        ('checkIn', 'Check-In'),
        ('checkOut', 'check-Out'),
    ]
    

    asset = models.ForeignKey(
        Assets,
        on_delete=models.PROTECT,
        related_name='assets',
        null=True
    )

    employee = models.ForeignKey(
        Employee,
        on_delete=models.PROTECT,
        related_name='employees',
        null=True
    )
    
    operation = models.CharField(
        max_length=20,
        choices=OPERATION_CHOICES,
        default='checkIn'
    )
    
    reserved = models.BooleanField(default=False)
    
    dateCheckIn = models.DateTimeField(auto_now_add=True)
    dateCheckOut = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.sector

    class Meta:
        db_table = 'tb_controlDevice'
        verbose_name = 'controlDevice'
        verbose_name_plural = 'controlDevices'