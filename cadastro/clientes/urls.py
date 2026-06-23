from django.urls import path

from .views import ClienteCreateView, ClienteDetailView, ClienteListView, ClienteUpdateView, ClienteDeleteView, HomeView, exportar_clientes_csv

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('cadastro/', ClienteCreateView.as_view(), name='cliente_cadastro'),
    path('lista/', ClienteListView.as_view(), name='cliente_lista'),
    path('exportar/', exportar_clientes_csv, name='cliente_exportar'),
    path('detalhes/<int:pk>/', ClienteDetailView.as_view(), name='cliente_detalhes'),
    path('editar/<int:pk>/', ClienteUpdateView.as_view(), name='cliente_editar'),
    path('excluir/<int:pk>/', ClienteDeleteView.as_view(), name='cliente_excluir'),
]