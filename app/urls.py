from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('dashboard.urls')),
    path('accounts/', include('accounts.urls')),
    path('assets/', include('assets.urls')),
    path('sample/', include('sample.urls')),
    path('client/', include('client.urls')),
    path('controlDevice/', include('controlDevice.urls')),
    path('sector/', include('sector.urls')),
    path('supplier/', include('supplier.urls')),
    path('wharehouse/', include('wharehouse.urls')),
    path('address/', include('address.urls')),
    path('service/', include('service.urls')),
    path('admin/', admin.site.urls),
]
