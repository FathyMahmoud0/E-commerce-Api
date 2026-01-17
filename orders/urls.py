from django.urls import path
from . import views
urlpatterns = [
    path('create_order/' , views.create_order , name ='create_order'),
    path('list_orders/' , views.list_orders , name ='list_orders'),
  
]
