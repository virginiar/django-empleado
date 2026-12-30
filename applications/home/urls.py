from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.IndexView.as_view()),
    path('lista/', views.PruebaListView.as_view()),
    path('lista-prueba/', views.ModeloPruebaListView.as_view()),
    path('nueva-prueba/', views.PruebaCreateView.as_view(), name='prueba_nueva'),
    path('resumen-foundation/', views.ResumeFoundationView.as_view(),
         name='resumen_foundation'),
    path('home1/', views.HomeTemplate1View.as_view(), name='home1'),
    path('home2/', views.HomeTemplate2View.as_view(), name='home2'),
    path('home3/', views.HomeTemplate3View.as_view(), name='home3'),
]
