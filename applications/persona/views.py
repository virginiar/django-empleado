from django.views.generic import ListView

# Modelos
from .models import Empleado

# Create your views here.
class ListAllEmpleados(ListView):
    # 1.- Listar todos los empleados de la empresa
    template_name = 'persona/list_all.html'
    model = Empleado


class ListByAreaEmpleados(ListView):
    # 2.- Listar todos los empleados que pertenecen a un área de la empresa
    template_name = 'persona/list_by_area.html'
    # queryset = Empleado.objects.filter(departamento__short_name='Contabilidad')

    def get_queryset(self):
        # El código que yo quiera
        area = self.kwargs['shortname']
        lista = Empleado.objects.filter(
            departamento__short_name = area)
        return lista

