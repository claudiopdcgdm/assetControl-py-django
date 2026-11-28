from django.shortcuts import render,get_object_or_404,redirect
from .models import Suppliers

# Create your views here.
def index(request):
    suppliers = Suppliers.objects.all()
    template_name = 'suppliers/index.html'
    context = {
        'suppliers':suppliers,
    }
    return render(request, template_name, context)

def create(request):
    pass

def update(request, id):
    pass

def details(request, id):
    pass