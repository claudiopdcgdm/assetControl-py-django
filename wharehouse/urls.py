from django.urls import path
from .views import *

urlpatterns = [
    path('', view=index, name="wharehouse_index"),
    path('create/', view=create, name="wharehouse_create"),
    path('update/<int:id>/', view=update, name="wharehouse_pdate"),
    path('details/<int:id>/', view=details, name="wharehouse_details"),
    
]
