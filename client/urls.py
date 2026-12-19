from django.urls import path
from .views import *

urlpatterns = [
    path('', view=index, name='client_index'),
    path('create/', view=create, name="client_create"),
    path('update/<int:id>/', view=update, name="client_update"),
    path('detail/<int:id>/', view=detail, name="client_detail"),
    path('delete/<int:id>/', view=delete, name="client_delete"),
    path('deleteLote/', view=delete_lote, name="client_delete_lote"),

]
