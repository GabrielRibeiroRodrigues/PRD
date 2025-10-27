"""
URLs do Sistema Solicita
"""
from django.urls import path
from . import views
from .views_auth import login_view, logout_view

app_name = 'solicita'

urlpatterns = [
    # Autenticação
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    
    # Página inicial
    path('', views.index, name='index'),
    
    # Minhas Ordens
    path('minhas-ordens/', views.minhas_ordens, name='minhas_ordens'),
    
    # Ordem de Serviço
    path('ordens/', views.OrdemServicoListView.as_view(), name='ordemservico_list'),
    path('ordens/<int:pk>/', views.OrdemServicoDetailView.as_view(), name='ordemservico_detail'),
    path('ordens/nova/', views.OrdemServicoCreateView.as_view(), name='ordemservico_create'),
    path('ordens/<int:pk>/editar/', views.OrdemServicoUpdateView.as_view(), name='ordemservico_update'),
    
    # Ações rápidas de tempo
    path('ordens/<int:os_pk>/acao/<str:acao>/', views.acao_rapida_tempo, name='acao_rapida_tempo'),
    
    # Andamento (mudança de status)
    path('ordens/<int:pk>/andamento/', views.andamento_create, name='andamento_create'),
    
    # Tempo (registro de eventos)
    path('andamento/<int:andamento_pk>/tempo/', views.tempo_create, name='tempo_create'),
    
    # Serviços da OS
    path('ordens/<int:os_pk>/servico/', views.os_servico_create, name='os_servico_create'),
    
    # Recursos da OS
    path('ordens/<int:os_pk>/recurso/', views.os_recurso_create, name='os_recurso_create'),
    
    # Relatórios
    path('relatorios/os/', views.relatorio_os, name='relatorio_os'),
]
