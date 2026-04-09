from django.shortcuts import render, redirect
from .models import Produto
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login as login_django
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import logout
def home(request):
    return render(request,'usuarios/home.html')


def cadastro(request):
    if request.method == "GET":
        return render(request,'usuarios/cadastro.html')
    else:
        username=request.POST.get('username')
        email=request.POST.get('email')
        senha=request.POST.get('senha')
        confirmar_senha = request.POST.get("confirmar_senha")
        if senha != confirmar_senha:
            messages.error(request, "As senhas não coincidem!")
            return render(request, "usuarios/cadastro.html")
        
        if User.objects.filter(username=username).first():
            messages.error(request,'Já existe um usuário com esse username')
            return render(request, "usuarios/cadastro.html")
        user=User.objects.create_user(username=username, email=email, password=senha)
        user.save()

        return redirect('login')
    
def login(request):
    if request.method == "GET":
        return render(request,'usuarios/login.html')
    else:
        username=request.POST.get('username')
        senha=request.POST.get('senha')

        user=authenticate(username=username, password=senha)
        if user:
            login_django(request, user)
            return redirect('paginaInicial')
        else:
            messages.error(request, 'Username ou senha invalidos')
            return render(request, 'usuarios/login.html')
        
@login_required(login_url="/auth/login/")
def paginaInicial(request):
    produtos=Produto.objects.filter(usuario=request.user)
    if request.method =="POST":
        nome=request.POST.get("nome")
        quantidade=request.POST.get("quantidade")
        if nome and quantidade:
            Produto.objects.create(
                nome=nome,
                quantidade=quantidade,
                usuario=request.user
            )
            return redirect("paginaInicial")
    return render(request, "usuarios/paginaInicial.html",{"produtos":produtos})

@login_required
def deletar_produto(request, id):
    produto = Produto.objects.get(id=id, usuario=request.user)
    produto.delete()
    return redirect('paginaInicial')


def logout_view(request):
    logout(request)
    return redirect('login')