# Importamos las librerías necesarias para la configuración de URLs
from django.contrib import admin
from django.urls import path, include

# Definimos las rutas principales del proyecto
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('inicio.urls')),
]