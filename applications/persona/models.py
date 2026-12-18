from django.db import models
from applications.departamento.models import Departamento

# Create your models here.
class Habilidades(models.Model):
    """
    Modelo para tabla de habilidades
    """
    habilidad = models.CharField('Habilidad', max_length=50)

    class Meta:
        verbose_name = 'Habilidad'
        verbose_name_plural = 'Habilidades'

    def __str__(self):
        return str(self.id) + '-' + self.habilidad
    
class Empleado(models.Model):
    """
    Modelo para tabla empleado
    """
    JOB_CHOICES = (
        ('0', 'CONTABLE'),
        ('1', 'ADMINISTRATIVO'),
        ('2', 'ECONOMISTA'),
        ('3', 'OTRO'),
    )

    first_name = models.CharField('Nombres', max_length=60)
    last_name = models.CharField('Apellidos', max_length=60)
    job = models.CharField('Trabajo', max_length=1, choices=JOB_CHOICES)
    departamento = models.ForeignKey(Departamento, on_delete=models.CASCADE)
    habilidades = models.ManyToManyField(Habilidades)

    def __str__(self):
        return str(self.id) + '-' + self.first_name + '-' + self.last_name
