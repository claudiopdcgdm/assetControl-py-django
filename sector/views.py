from django.shortcuts import render
from .models import Sector

def index(request):
    sectors = Sector.objects.all()
    template_name = 'sector/index.html'
    context = {
        'sectors':sectors,
    }
    return render(request, template_name, context)