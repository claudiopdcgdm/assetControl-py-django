from django.shortcuts import render,get_object_or_404,redirect
from .models import Supplier

# Create your views here.
def index(request):
    suppliers = Supplier.objects.all()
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