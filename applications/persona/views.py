from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView, 
    ListView,
    TemplateView,
    UpdateView)

# Modelos
from .models import Empleado

# Create your views here.
class InicioView(TemplateView):
    """ Vista que carga la página de inicio """
    template_name = 'inicio.html'


class ListAllEmpleados(ListView):
    # 1.- Listar todos los empleados de la empresa
    template_name = 'persona/list_all.html'
    paginate_by = 4
    ordering = 'first_name'
    context_object_name = 'empleados'

    def get_queryset(self):
        palabra_clave = self.request.GET.get("kword", '')
        lista = Empleado.objects.filter(
            full_name__icontains=palabra_clave
        )
        return lista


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

# 3.- Listar empleados por trabajo


# 4.- Listar los empleados por palabras clave
class ListEmpleadosByKword(ListView):
    """ Lista empleado por palabra clave """
    template_name = 'persona/list_by_kword.html'
    context_object_name = 'empleados'

    def get_queryset(self):
        # print('********************')
        palabra_clave = self.request.GET.get("kword", '')
        # print(palabra_clave)
        lista = Empleado.objects.filter(
            first_name = palabra_clave
        )
        return lista


class ListHabilidadesEmpleado(ListView):
    # 5.- Listar habilidades de un empleado
    template_name = 'persona/list_habilidades.html'
    context_object_name = 'habilidades'

    def get_queryset(self):
        empleado = Empleado.objects.get(id=2)
        return empleado.habilidades.all()


class EmpleadoDetailView(DetailView):
    model = Empleado
    template_name = 'persona/detail_empleado.html'

    def get_context_data(self, **kwargs):
        context = super(EmpleadoDetailView, self).get_context_data(**kwargs)
        # todo un proceso para determinar si es el empleado del mes
        context['titulo'] = 'Empleado del mes'
        return context


class SuccessView(TemplateView):
    template_name = "persona/success.html"


class EmpleadoCreateView(CreateView):
    template_name = "persona/add.html"
    model = Empleado
    # fields = ('__all__')
    fields = ['first_name', 'last_name', 'job', 'departamento', 'habilidades']
    success_url = reverse_lazy('persona_app:correcto')

    def form_valid(self, form):
        # logica del proceso
        empleado = form.save(commit=False)
        empleado.full_name = empleado.first_name + ' ' + empleado.last_name
        empleado.save()
        return super(EmpleadoCreateView, self).form_valid(form)
    

class EmpleadoUpdateView(UpdateView):
    template_name = "persona/update.html"
    model = Empleado
    fields = [
        'first_name',
        'last_name',
        'job',
        'departamento',
        'habilidades',
    ]
    success_url = reverse_lazy('persona_app:correcto')

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        print('************ MÉTODO post ****************')
        print('=====================')
        print(request.POST)
        print(request.POST['last_name'])
        return super().post(request, *args, **kwargs)

    def form_valid(self, form):
        # logica del proceso
        print('************ MÉTODO form valid ****************')
        print('****************************')
        return super(EmpleadoUpdateView, self).form_valid(form)


class EmpleadoDeleteView(DeleteView):
    model = Empleado
    template_name = "persona/delete.html"
    success_url = reverse_lazy('persona_app:correcto')
