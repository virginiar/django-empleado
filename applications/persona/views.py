from django.views.generic import ListView

# Modelos
from .models import Empleado

# Create your views here.
class ListAllEmpleados(ListView):
    # 1.- Listar todos los empleados de la empresa
    template_name = 'persona/list_all.html'
    model = Empleado
