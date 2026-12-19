from django.urls import path
from .views import *

urlpatterns = [
    path('', view=index, name="supplier_index"),
    # path('create/', view=create, name="supplier_create"),
    path('update/<int:id>/', view=update, name="supplier_update"),
    path('detail/<int:id>/', view=detail, name="supplier_detail"),
    path('delete/<int:id>/', view=delete, name="supplier_delete"),
    path('deleteLote/', view=delete_lote, name="supplier_delete_lote"),
    
]
