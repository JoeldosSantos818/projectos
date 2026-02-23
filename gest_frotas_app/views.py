from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
#from django.http import HttpResponse

def index(request):

    contexto = {
                "teste":"novo",
                "outro":"mais_novo",
                "depois":"antigo",
    }
    return render(request, "gest_frotas_app/index.html",contexto)


def servico(request):
    return render(request, "gest_frotas_app/servico.html")

def veiculo(request):
    return render(request, "gest_frotas_app/veiculo.html")

def motorista(request):
    return render(request, "gest_frotas_app/motorista.html")

def usuario(request):
    return render(request, "gest_frotas_app/usuario.html")

def mapa(request):
    return render(request, "gest_frotas_app/mapa.html")



def login_view(request):
    """
    View de login administrativo
    """
    # Se o usuário já estiver autenticado, redireciona para a página inicial
    if request.user.is_authenticated:
        return redirect('index')
    
    if request.method == 'POST':
       
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Validação básica
        if not username or not password:
            messages.error(request, 'Preencha todos os campos')
            return render(request, 'login.html')
        
        # Autenticar usuário
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Verifica se é um administrador (opcional)
            if user.is_staff or user.is_superuser:
                login(request, user)
                messages.success(request, f'Bem-vindo, {username}!')
                return redirect('index')  # Redireciona para página inicial
            else:
                messages.error(request, 'Acesso permitido apenas para administradores')
        else:
            messages.error(request, 'Usuário ou senha inválidos')
    
    return render(request, "gest_frotas_app/login.html")

def logout_view(request):
    """
    View de logout
    """
    logout(request)
    messages.success(request, 'Logout realizado com sucesso')
    return redirect('login')

@login_required
def index_view(request):
    """
    Página inicial do sistema (protegida por login)
    """
    context = {
        'usuario': request.user,
        'total_veiculos': 24,  # Exemplo - buscar do banco
        'total_motoristas': 18,  # Exemplo - buscar do banco
        'total_usuarios': 12,  # Exemplo - buscar do banco
    }
    return render(request, 'index.html', context)

# Opcional: View para recuperação de senha
def recuperar_senha(request):
    """
    View para recuperação de senha (implementar conforme necessidade)
    """
    if request.method == 'POST':
        email = request.POST.get('email')
        # Implementar lógica de recuperação de senha
        messages.success(request, 'Se o e-mail estiver cadastrado, você receberá instruções para recuperar sua senha.')
        return redirect('login')
    
    return render(request, 'recuperar_senha.html')
    

#from django.shortcuts import render, redirect
#from .forms import UserProfileForm
#
#def editar_perfil(request):
#    if request.method == "POST":
#        form = UserProfileForm(request.POST, instance=request.user)
#        if form.is_valid():
#            form.save()
#            return redirect("perfil")
#    else:
#        form = UserProfileForm(instance=request.user)
#    return render(request, "perfil/editar.html", {"form": form})
#
#
#
#from django.shortcuts import render, redirect
#from django.contrib.auth import authenticate, login
#from django.contrib.auth.decorators import login_required, user_passes_test
#from .forms import LoginForm
#
#def login_view(request):
#    if request.method == "POST":
#        form = LoginForm(request.POST)
#        if form.is_valid():
#            username = form.cleaned_data["username"]
#            password = form.cleaned_data["password"]
#            user = authenticate(request, username=username, password=password)
#            if user is not None:
#                login(request, user)
#                # Redireciona conforme o tipo de utilizador
#                if user.is_admin():
#                    return redirect("admin_dashboard")
#                elif user.is_funcionario():
#                    return redirect("funcionario_dashboard")
#                elif user.is_motorista():
#                    return redirect("motorista_dashboard")
#            else:
#                form.add_error(None, "Usuário ou senha inválidos")
#    else:
#        form = LoginForm()
#    return render(request, "login.html", {"form": form})
#
#
## Exemplo de proteção de view apenas para admin
#@login_required
#@user_passes_test(lambda u: u.is_admin())
#def admin_dashboard(request):
#    return render(request, "admin/dashboard.html")



