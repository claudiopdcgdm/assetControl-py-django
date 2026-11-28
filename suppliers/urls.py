from django.urls import path
from .views import *

urlpatterns = [
    path('', view=index, name="supplier_index"),
    path('create/', view=create, name="supplier_create"),
    path('update/<int:id>/', view=update, name="supplier_pdate"),
    path('details/<int:id>/', view=details, name="supplier_details"),
    
]
