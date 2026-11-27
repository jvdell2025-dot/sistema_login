from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm


def home(request):
    return render(request, 'principal/home.html')


def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('panel')
    else:
        form = UserCreationForm()
    return render(request, 'principal/registro.html', {'form': form})


@login_required
def panel(request):
    return render(request, 'principal/panel.html')


@login_required
def reportes(request):
    return render(request, 'principal/reportes.html')