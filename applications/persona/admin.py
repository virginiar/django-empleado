from django.contrib import admin

from .models import Empleado, Habilidades

# Register your models here.
class EmpleadoAdmin(admin.ModelAdmin):
    """
    Personalizando la visualización de la tabla Empleado
    """

    def full_name(self, obj):
        # print(obj.first_name)
        return obj.first_name + ' ' + obj.last_name

    list_display = (
        'id',
        'first_name',
        'last_name',
        'departamento',
        'job',
        'full_name',
    )

    search_fields = ('first_name',)
    list_filter = ('departamento', 'job', 'habilidades',)
    filter_horizontal = ('habilidades',)


admin.site.register(Habilidades)
admin.site.register(Empleado, EmpleadoAdmin)
