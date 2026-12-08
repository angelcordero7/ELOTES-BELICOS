# Importamos la función path y las vistas de la aplicación inicio
from django.urls import path
from . import views

# Definimos las rutas de nuestra aplicación inicio
urlpatterns = [
    path('', views.index, name='index'),
]