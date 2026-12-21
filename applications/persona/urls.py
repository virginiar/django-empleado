from django.urls import path
from . import views

urlpatterns = [
    path('listar-todos-empleados/', views.ListAllEmpleados.as_view()),
    path('listar-por-departamento/<shortname>',
         views.ListByAreaEmpleados.as_view()),
    path('buscar-empleado/', views.ListEmpleadosByKword.as_view()),
    path('listar-habilidades-empleado/', 
         views.ListHabilidadesEmpleado.as_view()),
    path('ver-empleado/<pk>', views.EmpleadoDetailView.as_view()),
    path('nuevo-empleado/', views.EmpleadoCreateView.as_view()),
]
