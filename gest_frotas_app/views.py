from django.shortcuts import render, redirect, get_object_or_404
from pyexpat.errors import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth import get_user_model
from rest_framework import viewsets, permissions
from .models import Mensagem
from .forms import MensagemForm

from .models import (
    User, Funcionario, Motorista, Veiculo,
    Rota, Viagem, Reclamacao, Relatorio
)
from .serializers import (
    UserSerializer, FuncionarioSerializer, MotoristaSerializer,
    VeiculoSerializer, RotaSerializer, ViagemSerializer,
    ReclamacaoSerializer, RelatorioSerializer
)

# ------------------------
# VIEWS BASEADAS EM TEMPLATE
# ------------------------
def index(request):
    return render(request, "gest_frotas_app/index.html")

def base(request):
    return render(request, "gest_frotas_app/base.html")

def servico(request):
    return render(request, "gest_frotas_app/servico.html")

def veiculo(request):
    return render(request, "gest_frotas_app/veiculo.html")

def motorista(request):
    return render(request, "gest_frotas_app/motorista.html")

def usuario(request):
    return render(request, "gest_frotas_app/usuario.html")


def mapa(request):
    veiculo = Veiculo.objects.all()
    dados = [
        {"placa": v.placa, "ano": v.ano, "chassi": v.chassi, "numero_motor":v.numero_motor, "quilometragem": v.quilometragem}
        for v in veiculo
    ]
    return render(request, "gest_frotas_app/mapa.html",{"veiculos" : dados})



def ajuda(request):
    return render(request, "gest_frotas_app/ajuda.html")

def mensagem(request):
    return render(request, "gest_frotas_app/mensagem.html")

def perfil(request):
    return render(request, "gest_frotas_app/perfil.html")

def notificacao(request):
    return render(request, "gest_frotas_app/notificacao.html")

def rotas(request):
    return render(request, "gest_frotas_app/rotas.html")

def inbox(request): 
    return render(request, "gest_frotas_app/inbox.html")

def outbox(request):
    return render(request, "gest_frotas_app/outbox.html")

def enviar_mensagem(request):
    if request.method == "POST":
        form = MensagemForm(request.POST)
        if form.is_valid():
            mensagem = form.save(commit=False)
            mensagem.remetente = request.user
            mensagem.save()
            return redirect("outbox")
    else:
        form = MensagemForm()
    return render(request, "gest_frotas_app/enviar_mensagem.html", {"form": form})

User = get_user_model()

def login_view(request):
    """
    View de login administrativo
    """
    if request.user.is_authenticated:
        return redirect('base')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if not username or not password:
            messages.error(request, 'Preencha todos os campos')
            return render(request, 'gest_frotas_app/login.html')
        
        if username == "Joel dos Santos" and password == "2007":
            user, created = User.objects.get_or_create(
                username="Joel dos Santos",
                defaults={"is_staff": True, "is_superuser": True}
            )
            if created:
                user.set_password("2007")
                user.save()
            
            user = authenticate(request, username="Joel dos Santos", password="2007")
            if user is not None:
                login(request, user)
                return redirect('base')
            else:
                messages.error(request, 'Erro na autenticação do usuário fixo')
        else:
            messages.error(request, 'Usuário ou senha inválidos')
    
    return render(request, "gest_frotas_app/login.html")

def logout_view(request):
    """
    View de logout
    """
    logout(request)
    messages.success(request, 'O logout foi realizado com sucesso')
    return redirect('login')

@login_required
def index_view(request):
    """
    Página inicial do sistema (protegida por login)
    """
    context = {
        'usuario': request.user,
        'total_veiculos': Veiculo.objects.count(),
        'total_motoristas': Motorista.objects.count(),
        'total_usuarios': User.objects.count(),
    }
    return render(request, 'gest_frotas_app/base.html', context)

def recuperar_senha(request):
    """
    View para recuperação de senha
    """
    if request.method == 'POST':
        email = request.POST.get('email')
        messages.success(request, 'Se o e-mail estiver cadastrado, você receberá instruções para recuperar sua senha.')
        return redirect('login')
    
    return render(request, 'gest_frotas_app/recuperar_senha.html')


# ------------------------
# VIEWS BASEADAS EM API (CRUD)
# ------------------------
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]  # só logados podem acessar


class FuncionarioViewSet(viewsets.ModelViewSet):
    queryset = Funcionario.objects.all()
    serializer_class = FuncionarioSerializer
    permission_classes = [permissions.IsAuthenticated]


class MotoristaViewSet(viewsets.ModelViewSet):
    queryset = Motorista.objects.all()
    serializer_class = MotoristaSerializer
    permission_classes = [permissions.IsAuthenticated]


class VeiculoViewSet(viewsets.ModelViewSet):
    queryset = Veiculo.objects.all()
    serializer_class = VeiculoSerializer
    permission_classes = [permissions.IsAuthenticated]


class RotaViewSet(viewsets.ModelViewSet):
    queryset = Rota.objects.all()
    serializer_class = RotaSerializer
    permission_classes = [permissions.IsAuthenticated]


class ViagemViewSet(viewsets.ModelViewSet):
    queryset = Viagem.objects.all()
    serializer_class = ViagemSerializer
    permission_classes = [permissions.IsAuthenticated]


class ReclamacaoViewSet(viewsets.ModelViewSet):
    queryset = Reclamacao.objects.all()
    serializer_class = ReclamacaoSerializer
    permission_classes = [permissions.IsAuthenticated]


class RelatorioViewSet(viewsets.ModelViewSet):
    queryset = Relatorio.objects.all()
    serializer_class = RelatorioSerializer
    permission_classes = [permissions.IsAuthenticated]




@login_required
def inbox(request):
    mensagens = Mensagem.objects.filter(destinatario=request.user).order_by("-data_envio")
    return render(request, "gest_frotas_app/inbox.html", {"mensagens": mensagens})

@login_required
def outbox(request):
    mensagens = Mensagem.objects.filter(remetente=request.user).order_by("-data_envio")
    return render(request, "gest_frotas_app/outbox.html", {"mensagens": mensagens})

@login_required
def enviar_mensagem(request):
    if request.method == "POST":
        form = MensagemForm(request.POST)
        if form.is_valid():
            mensagem = form.save(commit=False)
            mensagem.remetente = request.user
            mensagem.save()
            return redirect("outbox")
    else:
        form = MensagemForm()
    return render(request, "gest_frotas_app/enviar.html", {"form": form})





# ---------------- FUNCIONÁRIO ----------------
def listar_funcionarios(request):
    funcionarios = Funcionario.objects.all()
    return render(request, "gest_frotas_app/usuario.html", {"funcionarios": funcionarios})


def cadastrar_funcionario(request):
    if request.method == "POST":
        try:
            Funcionario.objects.create(
                nome=request.POST.get("nome"),
                departamento=request.POST.get("departamento"),
                telefone=request.POST.get("telefone"),
                email=request.POST.get("email"),
                password=request.POST.get("password"),
            )
            messages.success(request, "Funcionário cadastrado com sucesso!")
        except Exception as e:
            messages.error(request, f"Erro: {e}")
        return redirect("listar_funcionarios")
    return render(request, "gest_frotas_app/usuario.html")

def editar_funcionario(request, id):
    funcionario = get_object_or_404(Funcionario, id=id)
    if request.method == "POST":
        funcionario.nome = request.POST.get("nome")
        funcionario.departamento = request.POST.get("departamento")
        funcionario.telefone = request.POST.get("telefone")
        funcionario.email = request.POST.get("email")
        funcionario.password = request.POST.get("password")
        try:
            funcionario.save()
            messages.success(request, "Funcionário atualizado com sucesso!")
        except Exception as e:
            messages.error(request, f"Erro: {e}")
        return redirect("listar_funcionarios")
    return render(request, "gest_frotas_app/usuario.html", {"funcionario": funcionario})

def eliminar_funcionario(request, id):
    funcionario = get_object_or_404(Funcionario, id=id)
    try:
        funcionario.delete()
        messages.success(request, "Funcionário eliminado com sucesso!")
    except Exception as e:
        messages.error(request, f"Erro: {e}")
    return redirect("listar_funcionarios")


# ---------------- MOTORISTA ----------------
def listar_motoristas(request):
    motoristas = Motorista.objects.all()
    return render(request, "gest_frotas_app/motoristas.html", {"motoristas": motoristas})

def cadastrar_motorista(request):
    if request.method == "POST":
        try:
            Motorista.objects.create(
                nome=request.POST.get("nome"),
                cnh=request.POST.get("cnh"),
                telefone=request.POST.get("telefone"),
                email=request.POST.get("email"),
                password=request.POST.get("password"),
            )
            messages.success(request, "Motorista cadastrado com sucesso!")
        except Exception as e:
            messages.error(request, f"Erro: {e}")
        return redirect("listar_motoristas")
    return render(request, "gest_frotas_app/motoristas.html")

def editar_motorista(request, id):
    motorista = get_object_or_404(Motorista, id=id)
    if request.method == "POST":
        motorista.nome = request.POST.get("nome")
        motorista.cnh = request.POST.get("cnh")
        motorista.telefone = request.POST.get("telefone")
        motorista.email = request.POST.get("email")
        motorista.password = request.POST.get("password")
        try:
            motorista.save()
            messages.success(request, "Motorista atualizado com sucesso!")
        except Exception as e:
            messages.error(request, f"Erro: {e}")
        return redirect("listar_motoristas")
    return render(request, "gest_frotas_app/motoristas.html", {"motorista": motorista})

def eliminar_motorista(request, id):
    motorista = get_object_or_404(Motorista, id=id)
    try:
        motorista.delete()
        messages.success(request, "Motorista eliminado com sucesso!")
    except Exception as e:
        messages.error(request, f"Erro: {e}")
    return redirect("listar_motoristas")


# ---------------- VEÍCULO ----------------
def listar_veiculos(request):
    veiculos = Veiculo.objects.all()
    return render(request, "gest_frotas_app/veiculos.html", {"veiculos": veiculos})

def cadastrar_veiculo(request):
    if request.method == "POST":
        try:
            Veiculo.objects.create(
                placa=request.POST.get("placa"),
                marca=request.POST.get("marca"),
                modelo=request.POST.get("modelo"),
                ano=request.POST.get("ano"),
                quilometragem=request.POST.get("quilometragem"),
                chassi=request.POST.get("chassi"),
                numero_motor=request.POST.get("numero_motor"),
            )
            messages.success(request, "Veículo cadastrado com sucesso!")
        except Exception as e:
            messages.error(request, f"Erro: {e}")
        return redirect("listar_veiculos")
    return render(request, "gest_frotas_app/veiculos.html")

def editar_veiculo(request, id):
    veiculo = get_object_or_404(Veiculo, id=id)
    if request.method == "POST":
        veiculo.placa = request.POST.get("placa")
        veiculo.marca = request.POST.get("marca")
        veiculo.modelo = request.POST.get("modelo")
        veiculo.ano = request.POST.get("ano")
        veiculo.quilometragem = request.POST.get("quilometragem")
        veiculo.chassi = request.POST.get("chassi")
        veiculo.numero_motor = request.POST.get("numero_motor")
        try:
            veiculo.save()
            messages.success(request, "Veículo atualizado com sucesso!")
        except Exception as e:
            messages.error(request, f"Erro: {e}")
        return redirect("listar_veiculos")
    return render(request, "gest_frotas_app/veiculos.html", {"veiculo": veiculo})

def eliminar_veiculo(request, id):
    veiculo = get_object_or_404(Veiculo, id=id)
    try:
        veiculo.delete()
        messages.success(request, "Veículo eliminado com sucesso!")
    except Exception as e:
        messages.error(request, f"Erro: {e}")
    return redirect("listar_veiculos")





