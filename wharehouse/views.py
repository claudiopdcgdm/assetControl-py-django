from django.shortcuts import render,redirect, get_object_or_404
from django.http import HttpResponseForbidden, HttpResponse, JsonResponse
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.db.models import ProtectedError

# Create your views here.
from django.shortcuts import render,get_object_or_404,redirect
from .models import WhareHouse
from .forms import WhareHouseForm

def index(request):
    template_name = 'wharehouse/index.html'
    wharehouses = WhareHouse.objects.all()
    
    if request.method == 'POST':
        form = WhareHouseForm(request.POST)

        if form.is_valid():
            messages.success(request,'CRIADO com sucesso!!')
            form.save()
            return redirect('wharehouse_index')
    else:
        form = WhareHouseForm()
    
    context = {
        'form': form,
        'wharehouses':wharehouses
    }
    
    return render(request, template_name, context)


def create(request):
    if request.method == 'POST':
        form = WhareHouseForm(request.POST)

        if form.is_valid():
            wharehouse = form.save()

            return JsonResponse({
                'success': True,
                'id': wharehouse.id,
                'text': str(wharehouse)
            })

        return render(
            request,
            'wharehouse/create.html',
            {'form': form},
        )

    form = WhareHouseForm()

    return render(
        request,
        'wharehouse/create.html',
        {'form': form},
    )

def update(request, id):
    template_name = 'wharehouse/index.html'
    
    wharehouse = get_object_or_404(WhareHouse, id=id)
    wharehouses = WhareHouse.objects.all()

    if request.method == 'POST':
        form = WhareHouseForm(request.POST, instance=wharehouse)

        if form.is_valid():
            form.save()
            messages.success(request,'ATUALIZADO com sucesso!!')
            return redirect('wharehouse_index')
    else:
        form = WhareHouseForm(instance=wharehouse)

    context = {
        'form': form,
        'wharehouses': wharehouses,
        'wharehouse': wharehouses
    }

    return render(request, template_name, context)

def details(request, id):
    template_name = 'wharehouse/details.html'

    # if not request.headers.get('x-requested-with') == 'XMLHttpRequest':
    #    return HttpResponseForbidden('Acesso não permitido.')
    
    wharehouse = get_object_or_404(WhareHouse, id=id)
    context = {
        'wharehouse':wharehouse
    }
    return render(request, template_name, context)

def delete(request, id):
    if request.method == 'POST':
        wharehouse = get_object_or_404(WhareHouse, id=id)
        try:
            wharehouse.delete()
            messages.success(request,'exclusão efetuada com sucesso!!')
        except ProtectedError:
            messages.warning(request,'Não é possível excluir esta EMPRESA, pois existem ATIVOS vinculados.')
        return redirect('wharehouse_index')
    return redirect('wharehouse_index')

@require_POST
def delete_lote(request):

    ids = request.POST.getlist('ids[]')
    print("##### ids informados ###")
    print(ids)

    if not ids:
        messages.warning(request, 'Nenhum registro selecionado.')
        return redirect('wharehouse_index')

    try:
        wharehouse = WhareHouse.objects.filter(id__in=ids)
        quantidade = wharehouse.count()

        wharehouse.delete()

        messages.success(
            request,
            f'{quantidade} registro(s) excluído(s) com sucesso!'
        )

    except ProtectedError:
        messages.error(
            request,
            'Não foi possível excluir. Existem EMPRESAS vinculados a outros registros.'
        )

    return redirect('wharehouse_index')