from django.shortcuts import render,redirect, get_object_or_404
from .models import Supplier
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import ProtectedError
from .forms import SupplierForm
from django.http import HttpResponseForbidden,JsonResponse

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

def create(request):
    
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        print('#metodo POST')
        if form.is_valid():
            supplier = form.save()
            print('#form VALIDO')
            return JsonResponse({
                'success': True,
                'id': supplier.id,
                'text': str(supplier)
            })
        print('#form INVALIDO')
        return render(
            request,
            'supplier/create.html',
            {'form': form},
        )
    
    form = SupplierForm()

    return render(
        request,
        'supplier/create.html',
        {'form': form},
    )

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

@require_POST
def delete_lote(request):

    ids = request.POST.getlist('ids[]')
    print("##### ids informados ###")
    print(ids)

    if not ids:
        messages.warning(request, 'Nenhum registro selecionado.')
        return redirect('supplier_index')

    try:
        supplier = Supplier.objects.filter(id__in=ids)
        quantidade = supplier.count()

        supplier.delete()

        messages.success(
            request,
            f'{quantidade} registro(s) excluído(s) com sucesso!'
        )

    except ProtectedError:
        messages.error(
            request,
            'Não foi possível excluir. Existem EMPRESAS vinculados a outros registros.'
        )

    return redirect('supplier_index')