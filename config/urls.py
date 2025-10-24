# config/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Rota para o painel de administração
    path('admin/', admin.site.urls),
    
    # Conecta todas as rotas do seu App 'core' (incluindo o re_path) à raiz.
    path('', include('core.urls')), 
]