from django.urls import path
from. import views

urlpatterns=[
    path('cadastro/', views.cadastro, name='cadastro'),
    path('login/', views.login, name="login"),
    path('paginaInicial/', views.paginaInicial, name='paginaInicial'),
    path('deletar/<int:id>/', views.deletar_produto, name='deletar_produto'),
    path('logout/', views.logout_view, name='logout'),
]