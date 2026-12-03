from django.shortcuts import render,redirect, get_object_or_404
from django.http import HttpResponseForbidden,HttpResponse
from .models import Address
from .forms import AddressForm

def index(request):
    template_name = 'address/index.html'
    addresses = Address.objects.all()
    
    if request.method == 'POST':
        form = AddressForm(request.POST)

        if form.is_valid():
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
    
    template_name = 'address/create.html'

    if not request.headers.get('x-requested-with') == 'XMLHttpRequest':
       return HttpResponseForbidden('Acesso não permitido.')
    
    if request.method == 'POST':
            form = AddressForm(request.POST)
    
            if form.is_valid():
                form.save()
                return redirect('address_index')
    else:
        form = AddressForm()

    context = {
        'form': form,
    }

    return render(request, template_name, context)

def update(request, id):
    template_name = 'address/index.html'
    
    address = get_object_or_404(Address, id=id)
    addresses = Address.objects.all()

    if request.method == 'POST':
        form = AddressForm(request.POST, instance=address)

        if form.is_valid():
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
        address.delete()

        return redirect('address_index')