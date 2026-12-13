from django.urls import path
from .views import *


urlpatterns = [
    path('', view=index, name="sector_index"),
    path('create/', view=create, name='sector_create'),
    path('update/<int:id>/', view=update, name="sector_update"),
    path('detail/<int:id>/', view=detail, name="sector_detail"),
    path('delete/<int:id>/', view=delete, name="sector_delete"),
    path('deleteLote/', view=delete_lote, name="sector_delete_lote"),
    path('sector/duplicate/<int:id>/',view=sector_duplicate,name='sector_duplicate'),

]
