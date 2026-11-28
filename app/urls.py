from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('dashboard/', include('dashboard.urls')),
    path('assets/', include('assets.urls')),
    path('sample/', include('sample.urls')),
    path('client/', include('client.urls')),
    path('controlDevice/', include('controlDevice.urls')),
    path('sector/', include('sector.urls')),
    path('suppliers/', include('suppliers.urls')),
    path('wharehouse/', include('wharehouse.urls')),
    path('admin/', admin.site.urls),
]
