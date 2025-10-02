from django.shortcuts import render, redirect
from .forms import SenhaForm
from .models import Senha

def index(request):
    if request.method == 'POST':
        form = SenhaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = SenhaForm()
    senhas = Senha.objects.order_by('-id')[:5]  # últimas 5 senhas
    return render(request, 'senhas/home.html', {'form': form, 'senhas': senhas})



# NÃO faça isso no views.py
Senha.objects.all().delete()
