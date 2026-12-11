from django.urls import path
from .views import *


urlpatterns = [
    path('login/', view=login_view, name="account_login"),
    path('logout/', view=logout_view, name="account_logout"),
    path('users/', view=index, name="account_index"),
    path('update/<int:id>/', view=update, name='account_update'),
    path('detail/<int:id>/', view=detail, name="account_detail"),
    path('isActive/<int:id>/', view=isActive, name="account_isActive"),
]
