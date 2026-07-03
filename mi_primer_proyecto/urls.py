from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Enlazamos las rutas de nuestra aplicación de encuestas
    path('polls/', include('polls.urls')),
    
    # Ruta del panel de administración nativo de Django
    path('admin/', admin.site.urls),
]