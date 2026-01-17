from django.urls import path
from . import views
urlpatterns = [
    path('add_to_cart/' , views.add_to_cart , name = 'add_to_cart'),
    path('update_cartitem_quantity/' , views.update_cartitem_quantity , name = 'update_cartitem_quantity'),

]
