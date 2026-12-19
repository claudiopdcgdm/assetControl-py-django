from django.shortcuts import render,redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.http import HttpResponseForbidden,JsonResponse
from .models import Sector
from assets.models import Assets
from .forms import SectorForm
from django.contrib import messages
from django.db.models import ProtectedError


def index(request):
    template_name = 'sector/index.html'
    sectors = Sector.objects.all()
    
    if request.method == 'POST':
        form = SectorForm(request.POST)

        if form.is_valid():
            sector = form.save()
            equipments = form.cleaned_data['equipments']

            equipments.update(sector=sector)
            messages.success(request, 'Cadastro realizado com sucesso!')
            # return redirect('sector_index')
    else:
        form = SectorForm()
    
    context = {
        'form': form,
        'sectors':sectors
    }

    return render(request, template_name, context)

def create(request):
    template_name = 'sector/create.html'
    if request.method == 'POST':
        form = SectorForm(request.POST)

        if form.is_valid():
            sector = form.save()

            return JsonResponse({
                'success': True,
                'id': sector.id,
                'text': str(sector)
            })

        return render(
            request,
            template_name,
            {'form': form},
        )

    form = SectorForm()

    return render(
        request,
        template_name,
        {'form': form},
    )

def update(request, id):
    template_name = 'sector/index.html'

    sector = get_object_or_404(Sector, id=id)
    sectors = Sector.objects.all()

    if request.method == 'POST':
        form = SectorForm(request.POST, instance=sector)

        if form.is_valid():

            sector = form.save()

            equipments = form.cleaned_data['equipments']

            # Remove os ativos desmarcados
            Assets.objects.filter(
                sector=sector
            ).exclude(
                id__in=equipments.values_list('id', flat=True)
            ).update(sector=None)

            # Vincula os ativos selecionados
            equipments.update(sector=sector)

            messages.success(
                request,
                f"{sector.internal_address} atualizado com sucesso!"
            )

            return redirect('sector_index')

    else:
        form = SectorForm(instance=sector)

    context = {
        'form': form,
        'sectors': sectors,
        'sector': sector
    }

    return render(request, template_name, context)
# def update(request, id):
#     template_name = 'sector/index.html'
    
#     sector = get_object_or_404(Sector, id=id)
#     sectors = Sector.objects.all()

#     if request.method == 'POST':
#         form = SectorForm(request.POST, instance=sector)

#         if form.is_valid():
#             form.save()
#             messages.success(request,f"{sector.internal_address} atualiado com sucesso")
#             return redirect('sector_index')
#     else:
#         form = SectorForm(instance=sector)

#     context = {
#         'form': form,
#         'sectors': sectors,
#         'sector': sectors
#     }

#     return render(request, template_name, context)

# flag_view=false(deleção), flag_view=true (visual para detalhes, esconde os botões)
def detail(request,id,flag_view=True):
    flag_view = request.GET.get('flag_view', 'False') == 'True'
    template_name = 'sector/details.html'
    
    if not request.headers.get('x-requested-with') == 'XMLHttpRequest':
         return HttpResponseForbidden('Acesso não permitido.')
    
    sector = get_object_or_404(Sector, id=id)
    context = {
        'sector':sector,
        'flag_view': flag_view
    }
    return render(request, template_name, context)
    
def delete(request,id):
    if request.method == 'POST':
        sector = get_object_or_404(Sector, id=id)
        try:
            sector.delete()
            messages.success(request,'exclusão efetuada com sucesso!!')
        except ProtectedError:
            messages.warning(request,'Não é possível excluir este endereço, pois existem ATIVOS vinculados a ele.')
        return redirect('sector_index')
    return redirect('sector_index')

@require_POST
def delete_lote(request):

    ids = request.POST.getlist('ids[]')
    print("##### ids informados ###")
    print(ids)

    if not ids:
        messages.warning(request, 'Nenhum registro selecionado.')
        return redirect('sector_index')

    try:
        setores = Sector.objects.filter(id__in=ids)
        quantidade = setores.count()

        setores.delete()

        messages.success(
            request,
            f'{quantidade} registro(s) excluído(s) com sucesso!'
        )

    except ProtectedError:
        messages.error(
            request,
            'Não foi possível excluir. Existem setores vinculados a outros registros.'
        )

    return redirect('sector_index')

def sector_duplicate(request, id):
    template_name = 'sector/index.html'
    sector = get_object_or_404(Sector, id=id)
    sectors = Sector.objects.all()

    if request.method == 'POST':
        form = SectorForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Cadastro realizado com sucesso!')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"Erro! [{sector.internal_address}]: {error}")
    else:
        form = SectorForm(instance=sector)

    context = {
        'form': form,
        'sectors': sectors,
    }

    return render(request, template_name, context)

def sector_delete_checked(request, id):
    template_name = 'sector/index.html'
    sector = get_object_or_404(Sector, id=id)
    sectors = Sector.objects.all()

    if request.method == 'POST':
        form = SectorForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Cadastro realizado com sucesso!')
            # return redirect('sector_index')
    else:
        form = SectorForm(instance=sector)

    context = {
        'form': form,
        'sectors': sectors,
    }

    return render(request, template_name, context)
