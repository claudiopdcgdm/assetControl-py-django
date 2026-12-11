
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseForbidden,HttpResponse
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import user_passes_test
from .forms import UserForm, UserUpdateForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.utils.http import url_has_allowed_host_and_scheme
from .forms import LoginForm

User = get_user_model()

def login_view(request):
    if request.user.is_authenticated:
        return redirect('index_dashboard')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            next_url = request.POST.get('next')

            if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
                return redirect(next_url)

            return redirect('index_dashboard')

    else:
        form = LoginForm(request)

    context = {
        'form': form,
        'next': request.GET.get('next', '')
    }

    return render(request, 'accounts/login.html', context)

def logout_view(request):
    logout(request)
    return redirect('account_login')

def index(request):
    template_name = 'accounts/index.html'
    users = User.objects.all()

    if request.method == 'POST':

        form = UserForm(request.POST)

        if form.is_valid():

            user = form.save()

            messages.success(
                request,
                f'Usuário {user.username} criado com sucesso!'
            )

            return redirect('account_index')

    else:
        form = UserForm()

    context = {
        'form': form,
        'users':users
    }

    return render(request, template_name, context)

def update(request, id):
    template_name = 'accounts/index.html'
    
    user = get_object_or_404(User, id=id)
    if user.is_superuser:
        messages.warning(request, 'Não é permitido editar um administrador do sistema.')
        return redirect('account_index')
    
    users = User.objects.all()

    if request.method == 'POST':
        form = UserUpdateForm(request.POST, instance=user)

        if form.is_valid():
            messages.success(request,'ATUALIZADO com sucesso!!')
            form.save()
            return redirect('account_index')
    else:
        form = UserUpdateForm(instance=user)

    context = {
        'form': form,
        'users': users,
        'user': user,
        'update':True
    }

    return render(request, template_name, context)

def detail(request,id):
    template_name = 'accounts/detail.html'
    
    if not request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return HttpResponseForbidden('Acesso não permitido.')
    
    user = get_object_or_404(User, id=id)
    context = {
        'user':user
    }
    return render(request, template_name, context)

def isActive(request,id):
    user = get_object_or_404(User, id=id)
    show_msg = None

    if user.is_superuser:
        messages.warning(request, 'Não é permitido EDITAR um superusuário.')
        return redirect('account_index')

    if request.method == 'POST':
        
        if user.is_active:
            user.is_active = False
            show_msg = messages.success(request,f'Usuário {user.username} DESATIVADO!')
        else:
            user.is_active = True
            show_msg = messages.success(request,f'Usuário {user.username} ATIVADO!')

        user.save(update_fields=['is_active'])
        show_msg

    return redirect('account_index')