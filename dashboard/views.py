from django.shortcuts import render

def index(request):
    template_name = 'dashboard/index.html'
    context = {}
    return render(request, template_name, context)