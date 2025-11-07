# core/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Nota, Categoria
from .forms import LoginForm, NotaForm

def home(request, cat_id=None):
    # Pega todas as categorias para o menu
    categorias = Categoria.objects.all()
    
    if cat_id:
        # Se acessou /categoria/1/, filtra por esse ID
        categoria_ativa = get_object_or_404(Categoria, id=cat_id)
    else:
        # Se acessou /, pega a primeira categoria
        categoria_ativa = categorias.first() 

    if categoria_ativa:
        # Pega só as notas da categoria ativa
        notas = Nota.objects.filter(categoria=categoria_ativa).order_by('-data_criacao')
    else:
        notas = [] # Nenhuma nota se não houver categorias

    context = {
        'categorias': categorias,
        'categoria_ativa': categoria_ativa,
        'notas': notas,
    }
    return render(request, 'core/home.html', context)

def login_view(request):
    categorias = Categoria.objects.all() # Precisa para o menu no base.html
    
    if request.user.is_authenticated:
        return redirect('core:home')

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None and user.is_staff:
                login(request, user)
                return redirect('core:home')
            else:
                form.add_error(None, "Usuário ou senha incorretos.")
    else:
        form = LoginForm()
        
    context = {
        'form': form,
        'categorias': categorias,
        'categoria_ativa': None # Nenhuma aba ativa na tela de login
    }
    return render(request, 'core/login.html', context)

@login_required
def logout_view(request):
    logout(request)
    return redirect('core:home')

@login_required
def adicionar_nota(request):
    categorias = Categoria.objects.all() # Precisa para o menu no base.html

    if request.method == 'POST':
        form = NotaForm(request.POST, request.FILES)
        if form.is_valid():
            nota = form.save(commit=False)
            nota.autor = request.user
            nota.save()
            # Redireciona para a categoria que a nota foi adicionada
            return redirect('core:view_categoria', cat_id=nota.categoria.id) 
    else:
        form = NotaForm()
    
    context = {
        'form': form,
        'categorias': categorias,
        'categoria_ativa': None # Nenhuma aba ativa na tela de add
    }
    return render(request, 'core/adicionar_nota.html', context)

@login_required
def deletar_nota(request, nota_id):
    nota = get_object_or_404(Nota, id=nota_id)
    # Salva o ID da categoria ANTES de deletar a nota
    categoria_id_da_nota = nota.categoria.id 
    
    if request.user == nota.autor or request.user.is_superuser:
        nota.delete()
    
    # Redireciona de volta para a categoria de onde a nota foi deletada
    return redirect('core:view_categoria', cat_id=categoria_id_da_nota)