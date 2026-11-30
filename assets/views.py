from django.shortcuts import render,redirect, get_object_or_404
from django.http import HttpResponseForbidden
from .models import Assets,AssetType
from .forms import AssetForm, AssetTypeForm

# ASSETS
def index_asset(request):
    template_name = 'asset/index_asset.html'
    assets = Assets.objects.all().order_by('-create_at')
    context = {
        'assets': assets,
    }
    return render(request, template_name, context)

def create_asset(request):
    template_name = 'asset/create_asset.html'

    if request.method == 'POST':
        form = AssetForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('index_assets')

    else:
        form = AssetForm()

    context = {
        'form': form
    }

    return render(request, template_name, context)

def update_asset(request, id):
    template_name = 'asset/update_asset.html'
    context = {
        'id':id
    }
    return render(request, template_name, context)

def details_asset(request, id):
    template_name = 'asset/details_asset.html'
    asset = get_object_or_404(Assets,id=id)
    context = {
        'asset': asset,
    }
    return render(request, template_name, context)

def delete_asset(request, id):
    if request.method == 'POST':
        asset = get_object_or_404(Assets, id=id)
        asset.delete()

        return redirect('index_assets')



# TYPE_ASSETS
def create_type_asset(request):
    template_name = 'type_asset/index.html'
    assetTypes = AssetType.objects.all()

    if request.method == 'POST':
        form = AssetTypeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('create_type_asset')
    else:
        form = AssetTypeForm()

    context = {
        'form': form,
        'assetTypes':assetTypes
    }

    return render(request, template_name, context)

def update_type_asset(request, id):
    template_name = 'type_asset/index.html'

    assetType = get_object_or_404(AssetType, id=id)
    assetTypes = AssetType.objects.all()

    if request.method == 'POST':
        form = AssetTypeForm(request.POST, instance=assetType)

        if form.is_valid():
            form.save()
            return redirect('create_type_asset')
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
        assetType.delete()

        return redirect('create_type_asset')
