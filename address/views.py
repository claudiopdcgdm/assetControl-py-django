from django.shortcuts import render,redirect, get_object_or_404
from django.http import HttpResponseForbidden,JsonResponse
from django.contrib import messages
from .models import Address
from .forms import AddressForm
from django.db.models import ProtectedError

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


# def create(request):
#     print('ME CHAMOU FORA DO EMTODO POST')
#     if request.method == 'POST':
#         print('estou dentro DO METODO POST')
#         form = AddressForm(request.POST)

#         if form.is_valid():

#             form.save()
#             messages.success(request, "Endereço adicionado com sucesso!!")

#             return redirect('wharehouse_index')

#         return render(
#             request,
#             'address/create.html',
#             {'form': form},
#         )

#     form = AddressForm()

#     return render(
#         request,
#         'address/create.html',
#         {'form': form}
#     )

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