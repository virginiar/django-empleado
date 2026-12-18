from django.contrib import admin

from .models import Empleado, Habilidades

# Register your models here.
class EmpleadoAdmin(admin.ModelAdmin):
    """
    Personalizando la visualización de la tabla Empleado
    """
    list_display = (
        'first_name',
        'last_name',
        'departamento',
        'job',
    )


admin.site.register(Habilidades)
admin.site.register(Empleado, EmpleadoAdmin)
