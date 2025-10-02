from django import forms
from .models import Senha

class SenhaForm(forms.ModelForm):
    class Meta:
        model = Senha
        fields = ['numero', 'paciente', 'cor']
        widgets = {
            'cor': forms.Select(attrs={'class': 'form-control'})
        }
