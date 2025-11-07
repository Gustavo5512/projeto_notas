# core/urls.py
from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    # Página principal (vai mostrar a primeira categoria)
    path('', views.home, name='home'), 
    
    # Página específica para cada categoria (ex: /categoria/2/)
    path('categoria/<int:cat_id>/', views.home, name='view_categoria'), 

    # Nossas outras rotas
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('adicionar/', views.adicionar_nota, name='adicionar_nota'),
    path('deletar/<int:nota_id>/', views.deletar_nota, name='deletar_nota'),
]