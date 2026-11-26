from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Rotas versionadas da API
    path('api/v1/', include('api.urls', namespace='api')),

    # Autenticação por sessão para a Browsable API
    path('api-auth/', include('rest_framework.urls',
                              namespace='rest_framework')),

    # Painel administrativo do Django
    path('admin/', admin.site.urls),
]
