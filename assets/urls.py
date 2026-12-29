from django.urls import path
from . import views

urlpatterns = [
    # ASSET
    path('', views.index, name='index'),
    path('create/', views.create, name='create'),
    path('update/<int:id>/', views.update, name='update'),
    path('detail/<int:id>/', views.detail, name='detail'),
    path('delete/<int:id>/', views.delete, name='delete'),
    path('deleteLote/', views.delete_lote, name="asset_delete_lote"),

    # ASSETS TYPE
    path('assetType/', views.index_type_asset, name='index_type_asset'),
    path('assetType/create/', views.create_type_asset, name='create_type_asset'),
    path('assetType/update/<int:id>/', views.update_type_asset, name='update_type_asset'),
    path('assetType/details/<int:id>/', views.details_type_asset, name='details_type_asset'),
    path('assetType/delete/<int:id>/', views.delete_type_asset, name='delete_type_asset'),
    path('deleteTypeLote/', views.delete_type_lote, name="asset_type_delete_lote"),
]
