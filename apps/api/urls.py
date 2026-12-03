from django.urls import path

from . import views

app_name = 'api'

urlpatterns = [
    path('cursos/', views.curso_lista, name='curso-lista'),
    path('cursos/<int:pk>/', views.curso_detalle, name='curso-detalle'),
]