from django.shortcuts import render,redirect, get_object_or_404
from django.http import HttpResponseForbidden,JsonResponse,HttpResponse
from django.contrib import messages
from .models import Address
from .forms import AddressForm
from django.db.models import ProtectedError
from django.views.decorators.http import require_POST

def index(request):
    template_name = 'address/index.html'
    addresses = Address.objects.all()
    
    if request.method == 'POST':
        form = AddressForm(request.POST)
        if form.is_valid():
            messages.success(request,'CRIADO com sucesso!!')
            form.save()
            return redirect('address_index')
    else:
        form = AddressForm()
    
    context = {
        'form': form,
        'addresses':addresses
    }

    return render(request, template_name, context)


def create(request):

    if request.method == 'POST':
        form = AddressForm(request.POST)

        if form.is_valid():
            address = form.save()

            return JsonResponse({
                'success': True,
                'id': address.id,
                'text': str(address)
            })

        return render(
            request,
            'address/create.html',
            {'form': form},
        )

    form = AddressForm()

    return render(
        request,
        'address/create.html',
        {'form': form},
    )

def update(request, id):
    template_name = 'address/index.html'
    
    address = get_object_or_404(Address, id=id)
    addresses = Address.objects.all()

    if request.method == 'POST':
        form = AddressForm(request.POST, instance=address)

        if form.is_valid():
            messages.success(request,'ATUALIZADO com sucesso!!')
            form.save()
            return redirect('address_index')
    else:
        form = AddressForm(instance=address)
        

    context = {
        'form': form,
        'addresses': addresses,
        'address': address
    }

    return render(request, template_name, context)

def detail(request,id):
    template_name = 'address/detail.html'
    
    if not request.headers.get('x-requested-with') == 'XMLHttpRequest':
         return HttpResponseForbidden('Acesso não permitido.')
    
    address = get_object_or_404(Address, id=id)
    context = {
        'address':address
    }
    return render(request, template_name, context)
    
def delete(request,id):
    if request.method == 'POST':
        address = get_object_or_404(Address, id=id)
        try:
            address.delete()
            messages.success(request,'EXCLUSÃO efetuada com sucesso!!')
        except ProtectedError:
            messages.warning(request,'Não é possível excluir esta ENDEREÇO, pois existem EMPRESAS vinculadas.')
        return redirect('address_index')
    return redirect('address_index')

@require_POST
def delete_lote(request):

    ids = request.POST.getlist('ids[]')
    print("##### ids informados ###")
    print(ids)

    if not ids:
        messages.warning(request, 'Nenhum registro selecionado.')
        return redirect('address_index')

    try:
        address = Address.objects.filter(id__in=ids)
        quantidade = address.count()

        address.delete()

        messages.success(
            request,
            f'{quantidade} registro(s) excluído(s) com sucesso!'
        )

    except ProtectedError:
        messages.error(
            request,
            'Não foi possível excluir. Existem ENDEREÇOS vinculados a outros registros.'
        )

    return redirect('address_index')