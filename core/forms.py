from django import forms
from .models import Nota

class LoginForm(forms.Form):
    username = forms.CharField(max_length=100, label="Usuário")
    password = forms.CharField(widget=forms.PasswordInput, label="Senha")

class NotaForm(forms.ModelForm):
    class Meta:
        model = Nota
        fields = ['categoria', 'imagem', 'descricao']
        labels = {
            'categoria': 'Categoria',
            'imagem': 'Imagem da Nota',
            'descricao': 'Descrição (ex: "Total R$ 100,00")',
        }