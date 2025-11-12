from django.contrib.auth.models import User
from .views import register_view, login_view, logout_view, home_view, ProtectedView
from django.urls import path

urlpatterns = [
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('',login_view,name='login'),
    # path('', home_view, name='home'),
    path('home/', home_view, name='home'),
    path('protected/', ProtectedView.as_view(), name='protected'),
]
