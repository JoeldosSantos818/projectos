from django import forms
from .models import Funcionario, Motorista
from django.contrib.auth.hashers import make_password
from .models import Mensagem



class LoginForm(forms.Form):
    username = forms.CharField(label="Usuário", max_length=150)
    password = forms.CharField(label="Senha", widget=forms.PasswordInput)
 
 

class FuncionarioForm(forms.ModelForm):
    confirmar_password = forms.CharField(
        widget=forms.PasswordInput(),
        label="Confirmar senha"
    )

    class Meta:
        model = Funcionario
        fields = ["nome", "departamento", "telefone", "email", "password"]
        widgets = {
            "password": forms.PasswordInput(),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirmar = cleaned_data.get("confirmar_password")

        if password != confirmar:
            raise forms.ValidationError("As senhas não coincidem.")
        
        # Criptografa a senha antes de salvar
        cleaned_data["password"] = make_password(password)
        return cleaned_data


class MotoristaForm(forms.ModelForm):
    confirmar_password = forms.CharField(
        widget=forms.PasswordInput(),
        label="Confirmar senha"
    )

    class Meta:
        model = Motorista
        fields = ["nome", "cnh", "telefone", "email", "password"]
        widgets = {
            "password": forms.PasswordInput(),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirmar = cleaned_data.get("confirmar_password")

        if password != confirmar:
            raise forms.ValidationError("As senhas não coincidem.")
        
        cleaned_data["password"] = make_password(password)
        return cleaned_data


# --------------
# Formulário para mensagens internas
# ---------------

class MensagemForm(forms.ModelForm):
    class Meta:
        model = Mensagem
        fields = ["destinatario", "assunto", "corpo"]
        widgets = {
            "corpo": forms.Textarea(attrs={"rows": 4}),
        }
        def clean_corpo(self):
            corpo = self.cleaned_data.get("corpo", "falha ao obter corpo da mensagem")
            # Aqui você pode adicionar validações adicionais, como filtrar palavras ofensivas
              
            if "ofensivo" in corpo.lower():
                raise forms.ValidationError("O corpo da mensagem contém palavras ofensivas.")
            return corpo
    
