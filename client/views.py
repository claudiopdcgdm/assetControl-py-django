from django.shortcuts import render,redirect, get_object_or_404
from .models import Client

def index(request):
    template_name = 'client/index.html'
    clients = Client.objects.all().order_by('-create_at')
    context = {
        'clients': clients,
    }
    return render(request, template_name, context)