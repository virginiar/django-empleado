from django.urls import path
from . import views

app_name = "persona_app"

urlpatterns = [
    path('', views.InicioView.as_view(), name='inicio'),
    path('listar-todos-empleados/',
         views.ListAllEmpleados.as_view(), name='empleados_all'),
    path('listar-por-departamento/<shortname>',
         views.ListByAreaEmpleados.as_view()),
    path('buscar-empleado/', views.ListEmpleadosByKword.as_view()),
    path('listar-habilidades-empleado/', 
         views.ListHabilidadesEmpleado.as_view()),
    path('ver-empleado/<pk>', views.EmpleadoDetailView.as_view(),
         name='empleado_detail'),
    path('nuevo-empleado/', views.EmpleadoCreateView.as_view()),
    path('correcto/', views.SuccessView.as_view(), name='correcto'),
    path('modificar-empleado/<pk>/', views.EmpleadoUpdateView.as_view(),
         name='modificar_empleado'),
    path('eliminar-empleado/<pk>/', views.EmpleadoDeleteView.as_view(),
         name='eliminar_empleado'),
]
