
from django.urls import path,include
from . import views
urlpatterns = [
    
    path('registar/',views.registar , name = 'registar'),
    path('login/',views.user_login , name = 'login'),
    path('change_password/',views.change_password , name = 'change_password'),
    path('reset_password/',views.reset_password, name = 'reset_password'),


]