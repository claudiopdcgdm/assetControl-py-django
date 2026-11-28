from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='client_index'),
    # path('create/', views.create, name='create_assets'),
    # path('update/<int:id>/', views.update, name='update_assets'),
    # path('details/<int:id>/', views.details, name='details_assets'),
]
