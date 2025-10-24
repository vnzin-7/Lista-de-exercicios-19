# core/views.py

from django.http import HttpResponse, HttpResponseRedirect # <-- NOVO IMPORT

def site(request, dominio):
    """
    Recebe um domínio (que a regex já validou ser .com ou .org)
    e redireciona o usuário para o endereço completo com HTTPS.
    """
    
    # A variável 'dominio' será, por exemplo, 'google.com'
    url_completa = f"https://{dominio}"
    
    # Redireciona o usuário para a URL completa.
    # Isto envia um status HTTP 302 (Found) ao navegador.
    return HttpResponseRedirect(url_completa)
    
    # Para fins de teste, você pode usar a linha abaixo e comentar a de cima:
    # return HttpResponse(f"<h1>Redirecionando para: {url_completa}</h1>")