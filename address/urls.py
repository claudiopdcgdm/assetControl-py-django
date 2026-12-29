from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='address_index'),
    path('create/', views.create, name='address_create'),
    path('update/<int:id>/', views.update, name='address_update'),
    path('detail/<int:id>/', views.detail, name='address_detail'),
    path('delete/<int:id>/', views.delete, name='address_delete'),
    path('deleteLote/', views.delete_lote, name="address_delete_lote"),
]
