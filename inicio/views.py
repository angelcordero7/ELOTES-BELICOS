# importamos la función render para poder renderizar nuestras vistas
from django.shortcuts import render

# Creamos nuestra vista index que renderiza el template index.html
def index(request):
    # renderizamos el template index.html y lo retornamos como respuesta
    return render(request, 'index.html')