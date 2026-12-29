from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.IndexView.as_view()),
    path('lista/', views.PruebaListView.as_view()),
    path('lista-prueba/', views.ModeloPruebaListView.as_view()),
    path('nueva-prueba/', views.PruebaCreateView.as_view(), name='prueba_nueva'),
    path('resumen-foundation/', views.ResumeFoundationView.as_view(),
         name='resumen_foundation'),
]
