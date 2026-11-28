from django.shortcuts import render
from .models import ControlDevice

# Create your views here.
def index(request):
    controlDevices = ControlDevice.objects.all()
    template_name = 'controlDevice/index.html'
    context = {
        'controlDevices':controlDevices,
    }
    return render(request, template_name, context)