from django import forms
from .models import Funcionario


class FuncionariosForm(forms.ModelForm):
    class Meta:
        model = Funcionario
        fields = ["nome", "sobrenome", "cpf", "tempoServico", "remuneracao"]
