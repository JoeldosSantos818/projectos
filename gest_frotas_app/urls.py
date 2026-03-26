from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    enviar_mensagem, inbox, index, base, listar_funcionarios, outbox, servico, veiculo, motorista, usuario, mapa, ajuda,
    mensagem, perfil, notificacao, rotas, login_view, logout_view,
    index_view, 
    UserViewSet, FuncionarioViewSet, MotoristaViewSet,
    VeiculoViewSet, RotaViewSet, ViagemViewSet,
    ReclamacaoViewSet, RelatorioViewSet
)

# ------------------------
# API ROUTER (DRF)
# ------------------------
router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'funcionarios', FuncionarioViewSet)
router.register(r'motoristas', MotoristaViewSet)
router.register(r'veiculos', VeiculoViewSet)
router.register(r'rotas', RotaViewSet)
router.register(r'viagens', ViagemViewSet)
router.register(r'reclamacoes', ReclamacaoViewSet)
router.register(r'relatorios', RelatorioViewSet)

# ------------------------
# URLS
# ------------------------
urlpatterns = [
    # Views baseadas em templates
    path('', index, name="index"),
    path('base/', base, name="base"),
    path('servico/', servico, name="servico"),
    path('veiculo/', veiculo, name="veiculo"),
    path('motorista/', motorista, name="motorista"),
    path('usuario/', usuario, name="usuario"),
    path('mapa/', mapa, name="mapa"),
    path('ajuda/', ajuda, name="ajuda"),
    path('mensagem/', mensagem, name="mensagem"),
    path('perfil/', perfil, name="perfil"),
    path('notificacao/', notificacao, name="notificacao"),
    path('rotas/', rotas, name="rotas"),
    path('login/', login_view, name="login"),
    path('logout/', logout_view, name="logout"),
    path('index_view/', index_view, name="index_view"),
  
    path('inbox/', inbox, name="inbox"),
    path('outbox/', outbox, name="outbox"),
    path('enviar_mensagem/', enviar_mensagem, name="enviar_mensagem"),
    path('funcionarios/', listar_funcionarios, name="listar_funcionarios"),

    # API endpoints
    path('api/', include(router.urls)),
]
