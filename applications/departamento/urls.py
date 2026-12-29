from django.urls import path

from . import views

app_name = "departamento_app"

urlpatterns = [
    path(
        'nuevo-departamento/',
        views.NewDepartamentoView.as_view(),
        name='nuevo_departamento'
    ),
]
