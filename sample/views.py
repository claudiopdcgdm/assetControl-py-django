from django.shortcuts import render

def badrequest(request):
    template_name = 'sample/404.html'
    context ={}
    return render(request,template_name, context)

def blank(request):
    template_name = 'sample/blank.html'
    context = {}
    return render(request, template_name, context)


def buttons(request):
    template_name = 'sample/buttons.html'
    context = {}
    return render(request, template_name, context)


def cards(request):
    template_name = 'sample/cards.html'
    context = {}
    return render(request, template_name, context)


def charts(request):
    template_name = 'sample/charts.html'
    context = {}
    return render(request, template_name, context)


def forgot_password(request):
    template_name = 'sample/forgot-password.html'
    context = {}
    return render(request, template_name, context)


def login(request):
    template_name = 'sample/login.html'
    context = {}
    return render(request, template_name, context)


def register(request):
    template_name = 'sample/register.html'
    context = {}
    return render(request, template_name, context)


def utilities_animation(request):
    template_name = 'sample/utilities-animation.html'
    context = {}
    return render(request, template_name, context)


def utilities_border(request):
    template_name = 'sample/utilities-border.html'
    context = {}
    return render(request, template_name, context)


def utilities_color(request):
    template_name = 'sample/utilities-color.html'
    context = {}
    return render(request, template_name, context)


def utilities_other(request):
    template_name = 'sample/utilities-other.html'
    context = {}
    return render(request, template_name, context)