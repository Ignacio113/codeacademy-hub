from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from . import views

app_name = 'api'

urlpatterns = [
    path('cursos/', views.curso_lista, name='curso-lista'),
    path('cursos/<int:pk>/', views.curso_detalle, name='curso-detalle'),
    path('token/', TokenObtainPairView.as_view(), name='token-obtener'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refrescar'),
]