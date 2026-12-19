from django.shortcuts import render,redirect, get_object_or_404
from django.contrib import messages
from django.db.models import ProtectedError
from django.views.decorators.http import require_POST
from .models import Client
from .forms import ClientForm
from django.http import HttpResponseForbidden,JsonResponse

def index(request):
    template_name = 'client/index.html'
    clients = Client.objects.all()
    
    if request.method == 'POST':
        form = ClientForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request,'Ativo incluido com sucesso')
            return redirect('client_index')
    else:
        form = ClientForm()
    
    context = {
        'form': form,
        'clients':clients
    }

    return render(request, template_name, context)

def create(request):

    if request.method == 'POST':
        form = ClientForm(request.POST)

        if form.is_valid():
            client = form.save()

            return JsonResponse({
                'success': True,
                'id': client.id,
                'text': str(client)
            })

        return render(
            request,
            'client/create.html',
            {'form': form},
        )

    form = ClientForm()

    return render(
        request,
        'client/create.html',
        {'form': form},
    )

def update(request, id):
    template_name = 'client/index.html'
    
    client = get_object_or_404(Client, id=id)
    clients = Client.objects.all()

    if request.method == 'POST':
        form = ClientForm(request.POST, instance=client)

        if form.is_valid():
            messages.success(request,'Cliente atualizado com sucesso')
            form.save()
            return redirect('client_index')
    else:
        form = ClientForm(instance=client)

    context = {
        'form': form,
        'clients': clients,
        'client': client
    }

    return render(request, template_name, context)

def detail(request,id):

    template_name = 'client/details.html'
    
    if not request.headers.get('x-requested-with') == 'XMLHttpRequest':
         return HttpResponseForbidden('Acesso não permitido.')
    
    client = get_object_or_404(Client, id=id)
    context = {
        'client':client
    }
    return render(request, template_name, context)
    
def delete(request,id):
    if request.method == 'POST':
        client = get_object_or_404(Client, id=id)
        try:
            client.delete()
            messages.success(request,'Cliente excluido com sucesso')
            return redirect('client_index')
        except ProtectedError:
            messages.warning(request,'Não é possível excluir esta CLIENTE, pois existem ITENS vinculados.')
            return redirect('client_index')
    return redirect('client_index')

@require_POST
def delete_lote(request):

    ids = request.POST.getlist('ids[]')
    print("##### ids informados ###")
    print(ids)

    if not ids:
        messages.warning(request, 'Nenhum registro selecionado.')
        return redirect('client_index')

    try:
        client = Client.objects.filter(id__in=ids)
        quantidade = client.count()

        client.delete()

        messages.success(
            request,
            f'{quantidade} registro(s) excluído(s) com sucesso!'
        )

    except ProtectedError:
        messages.error(
            request,
            'Não foi possível excluir. Existem CLIENTES vinculados a outros registros.'
        )

    return redirect('client_index')
