from django.shortcuts import render,redirect, get_object_or_404
from .models import Supplier
from django.contrib import messages
from django.db.models import ProtectedError
from .forms import SupplierForm
from django.http import HttpResponseForbidden

def index(request):
    template_name = 'supplier/index.html'
    suppliers = Supplier.objects.all()
    
    if request.method == 'POST':
        form = SupplierForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request,'CRIADO com sucesso!!')
            return redirect('supplier_index')
    else:
        form = SupplierForm()
    
    context = {
        'form': form,
        'suppliers':suppliers
    }

    return render(request, template_name, context)

def update(request, id):
    template_name = 'supplier/index.html'
    
    supplier = get_object_or_404(Supplier, id=id)
    suppliers = Supplier.objects.all()

    if request.method == 'POST':
        form = SupplierForm(request.POST, instance=supplier)

        if form.is_valid():
            form.save()
            messages.success(request,'ATUALIZADO com sucesso!!')
            return redirect('supplier_index')
    else:
        form = SupplierForm(instance=supplier)

    context = {
        'form': form,
        'suppliers': suppliers,
        'supplier': supplier
    }

    return render(request, template_name, context)

def detail(request,id):

    template_name = 'supplier/details.html'
    
    if not request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return HttpResponseForbidden('Acesso não permitido.')
    
    supplier = get_object_or_404(Supplier, id=id)
    context = {
        'supplier':supplier
    }
    return render(request, template_name, context)
    
def delete(request,id):
    if request.method == 'POST':
        supplier = get_object_or_404(Supplier, id=id)
        try:
            supplier.delete()
            messages.success(request,'Fornecedor excluido com sucesso')
            return redirect('supplier_index')
        except ProtectedError:
            messages.warning(request,'Não é possível excluir esta FORNECEDOR, pois existem ITENS vinculados.')
            return redirect('supplier_index')
    return redirect('supplier_index')