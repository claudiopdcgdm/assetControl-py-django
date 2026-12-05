from django.shortcuts import render,redirect, get_object_or_404
from django.http import HttpResponseForbidden
from .models import Sector
from .forms import SectorForm
from django.contrib import messages

def index(request):
    template_name = 'sector/index.html'
    sectors = Sector.objects.all()
    
    if request.method == 'POST':
        form = SectorForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Cadastro realizado com sucesso!')
            # return redirect('sector_index')
    else:
        form = SectorForm()
    
    context = {
        'form': form,
        'sectors':sectors
    }

    return render(request, template_name, context)

def update(request, id):
    template_name = 'sector/index.html'
    
    sector = get_object_or_404(Sector, id=id)
    sectors = Sector.objects.all()

    if request.method == 'POST':
        form = SectorForm(request.POST, instance=sector)

        if form.is_valid():
            form.save()
            return redirect('sector_index')
    else:
        form = SectorForm(instance=sector)

    context = {
        'form': form,
        'sectors': sectors,
        'sector': sectors
    }

    return render(request, template_name, context)

def detail(request,id):
    template_name = 'sector/details.html'
    
    if not request.headers.get('x-requested-with') == 'XMLHttpRequest':
         return HttpResponseForbidden('Acesso não permitido.')
    
    sector = get_object_or_404(Sector, id=id)
    context = {
        'sector':sector
    }
    return render(request, template_name, context)
    
def delete(request,id):
    if request.method == 'POST':
        sector = get_object_or_404(Sector, id=id)
        sector.delete()

        return redirect('sector_index')