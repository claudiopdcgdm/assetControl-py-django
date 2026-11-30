from django.urls import path
from .views import *

urlpatterns = [
    path('', view=index, name="wharehouse_index"),
    path('update/<int:id>/', view=update, name="wharehouse_update"),
    path('details/<int:id>/', view=details, name="wharehouse_details"),
    path('delete/<int:id>/', view=delete, name='wharehouse_delete'),
]
