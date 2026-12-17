from django.urls import path
from . import views

urlpatterns = [
    path('teste/', views.get_teste, name='get_teste'),
    path('get-countries/', views.read_countries, name='countries'),
    path('get-ufs/<str:id_country>/', views.read_ufs, name='ufs'),
    path('get-cities/<str:id_federation>/', views.read_cities, name='cities'),
    
    
]
