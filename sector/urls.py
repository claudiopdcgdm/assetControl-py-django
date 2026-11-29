from django.urls import path
from .views import *


urlpatterns = [
    path('', view=index, name="sector_index"),
    path('update/<int:id>/', view=update, name="sector_update"),
    path('detail/<int:id>/', view=detail, name="sector_detail"),
    path('delete/<int:id>/', view=delete, name="sector_delete"),
]
