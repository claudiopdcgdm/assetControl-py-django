from django.shortcuts import render

# Create your views here.
from django.shortcuts import render,get_object_or_404,redirect
from .models import WhareHouse
from .forms import WhareHouseForm

def index(request):
    pass

def create(request):
    template_name = 'wharehouse/create.html'
    wharehouses = WhareHouse.objects.all()
    
    if request.method == 'POST':
        form = WhareHouseForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('wharehouse_create')
    else:
        form = WhareHouseForm()
    
    context = {
        'form': form,
        'wharehouses':wharehouses
    }
    
    return render(request, template_name, context)

 
   

    

def update(request, id):
    pass

def details(request, id):
    pass