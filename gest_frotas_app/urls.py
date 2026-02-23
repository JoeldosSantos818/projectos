from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("servico/", views.servico, name="servico"),
    path("usuario/", views.usuario, name="usuario"),
    path("motorista/", views.motorista, name="motorista"),
    path("veiculo/", views.veiculo, name="veiculo"),
    path("mapa/", views.mapa, name="mapa"),
    path('login/', views.login_view, name='login'),

]

