from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_asset, name='index_assets'),
    path('create/', views.create_asset, name='create_assets'),
    path('update/<int:id>/', views.update_asset, name='update_assets'),
    path('details/<int:id>/', views.details_asset, name='details_assets'),
    path('delete/<int:id>/', views.delete_asset, name='delete_asset'),

    path('assetType/create/', views.create_type_asset, name='create_type_asset'),
    path('assetType/update/<int:id>/', views.update_type_asset, name='update_type_asset'),
    path('assetType/details/<int:id>/', views.details_type_asset, name='details_type_asset'),
    path('assetType/delete/<int:id>/', views.delete_type_asset, name='delete_type_asset'),
]
