from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.http import HttpResponseForbidden,JsonResponse
from .models import Assets,AssetType
from .forms import AssetForm, AssetTypeForm
from django.db.models import ProtectedError

# ASSETS
def index(request):
    template_name = 'asset/index.html'
    assets = Assets.objects.all().order_by('-create_at')
    form = AssetForm()
    context = {
        'assets': assets,
        'form': form,  #por causa do checkbox acções
    }
    return render(request, template_name, context)

def create(request):
    template_name = 'asset/create.html'

    if request.method == 'POST':
        form = AssetForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request,'Ativo incluido com sucesso')
            return redirect('create')

    else:
        form = AssetForm()

    context = {
        'form': form
    }

    return render(request, template_name, context)

def update(request, id):
    template_name = 'asset/update.html'

    asset = get_object_or_404(Assets, id=id)

    if request.method == 'POST':
        form = AssetForm(request.POST, instance=asset)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                f'Ativo {asset} atualizado com sucesso!'
            )

            return redirect('index')

    else:
        form = AssetForm(instance=asset)

    context = {
        'form': form,
        'id': id,
        'asset': asset
    }

    return render(request, template_name, context)

def detail(request, id):
    template_name = 'asset/detail.html'

    if not request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return HttpResponseForbidden('Acesso não permitido.')
    
    asset = get_object_or_404(Assets,id=id)
    context = {
        'asset': asset,
    }
    return render(request, template_name, context)

def delete(request, id):
    if request.method == 'POST':
        asset = get_object_or_404(Assets, id=id)
        try:
            if asset.status != 'desativado':
                messages.warning(request,'Não é possível excluir este ativo, pois ele está em ATIVO no sistema.')
                return redirect('index')
            asset.delete()
            messages.success(request, 'Ativo excluído com sucesso!')
            return redirect('index')
        except ProtectedError:
            messages.warning(request,'Não é possível excluir esta A ATIVO, pois existem ITENS vinculadas.')
        return redirect('index')

@require_POST
def delete_lote(request):

    ids = request.POST.getlist('ids[]')
    print("##### ids informados ###")
    print(ids)

    if not ids:
        messages.warning(request, 'Nenhum registro selecionado.')
        return redirect('index')

    try:
        assets = Assets.objects.filter(id__in=ids)
        quantidade = assets.count()

        assets.delete()

        messages.success(
            request,
            f'{quantidade} registro(s) excluído(s) com sucesso!'
        )

    except ProtectedError:
        messages.error(
            request,
            'Não foi possível excluir. Existem setores vinculados a outros registros.'
        )

    return redirect('index')

# TYPE_ASSETS
def index_type_asset(request):
    template_name = 'type_asset/index.html'
    assetTypes = AssetType.objects.all()
    
    if request.method == 'POST':
        form = AssetTypeForm(request.POST)

        if form.is_valid():
            messages.success(request,'Tipo incluido com sucesso')
            form.save()
            return redirect('index_type_asset')
    else:
        form = AssetTypeForm()

    context = {
        'form': form,
        'assetTypes':assetTypes
    }

    return render(request, template_name, context)

def create_type_asset(request):
    if request.method == 'POST':
        form = AssetTypeForm(request.POST)

        if form.is_valid():
            assetType = form.save()

            return JsonResponse({
                'success': True,
                'id': assetType.id,
                'text': str(assetType)
            })

        return render(
            request,
            'type_asset/create.html',
            {'form': form},
        )

    form = AssetTypeForm()

    return render(
        request,
        'type_asset/create.html',
        {'form': form},
    )

def update_type_asset(request, id):
    template_name = 'type_asset/index.html'

    assetType = get_object_or_404(AssetType, id=id)
    assetTypes = AssetType.objects.all()

    if request.method == 'POST':
        form = AssetTypeForm(request.POST, instance=assetType)

        if form.is_valid():
            messages.success(request,'Ativo Atualizado com sucesso')
            form.save()
            return redirect('index_type_asset')
    else:
        form = AssetTypeForm(instance=assetType)

    context = {
        'form': form,
        'assetTypes': assetTypes,
        'assetType': assetType
    }
    
    return render(request, template_name, context)

def details_type_asset(request, id):
    template_name = 'type_asset/details.html'
    if not request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return HttpResponseForbidden('Acesso não permitido.')
    assetType = get_object_or_404(AssetType, id=id)
    context = {
        'assetType':assetType
    }
    
    return render(request, template_name, context)

def delete_type_asset(request, id):
    if request.method == 'POST':
        assetType = get_object_or_404(AssetType, id=id)
        try:
            assetType.delete()
            messages.success(request, 'Ativo excluído com sucesso!')
            return redirect('index_type_asset')
        except ProtectedError:
            messages.warning(request,'Não é possível excluir esta TIPO, pois existem ATIVOS vinculadas.')
        return redirect('index_type_asset')
    return redirect('index_type_asset')

@require_POST
def delete_type_lote(request):

    ids = request.POST.getlist('ids[]')
    print("##### ids informados ###")
    print(ids)

    if not ids:
        messages.warning(request, 'Nenhum registro selecionado.')
        return redirect('index_type_asset')

    try:
        asset_type = AssetType.objects.filter(id__in=ids)
        quantidade = asset_type.count()

        asset_type.delete()

        messages.success(
            request,
            f'{quantidade} registro(s) excluído(s) com sucesso!'
        )

    except ProtectedError:
        messages.error(
            request,
            'Não foi possível excluir. Existem EMPRESAS vinculados a outros registros.'
        )

    return redirect('index_type_asset')
