from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='address_index'),
    path('update/<int:id>/', views.update, name='address_update'),
    path('detail/<int:id>/', views.detail, name='address_details'),
    path('delete/<int:id>/', views.delete, name='address_delete'),
]
