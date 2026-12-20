from django.urls import path
from . import views

urlpatterns = [
    path('listar-todos-empleados/', views.ListAllEmpleados.as_view()),
    path('listar-por-departamento/',
         views.ListByAreaEmpleados.as_view()),
]
