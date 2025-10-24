# core/urls.py

# Garanta que 're_path' está importado!
from django.urls import re_path
from . import views

urlpatterns = [
    # Rota: /site/google.com/
    re_path(
        r'^site/(?P<dominio>[\w-]+\.(com|org))/$', 
        views.site, 
        name='site'
    ),
]