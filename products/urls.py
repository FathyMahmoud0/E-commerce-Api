from django.urls import path
from . import views
urlpatterns = [
    path('products_list/' , views.product_list , name = 'products_list'),
    path('product_detail/<str:slug>/' , views.product_detail , name = 'product_detail'),
    path('categories_list/' , views.category_list, name = 'categories_list'),
    path('category_detail/<str:slug>/' , views.category_detail , name = 'category_detail'),
    path('search/' , views.search_products, name = 'search_products'),
    path('ai_search/' , views.ai_search, name = 'ai_search'),
    path('product_review/<str:slug>/' , views.review, name = 'product_review'),
    path('delete_review/<str:slug>/' , views.delete_review, name = 'delete_review'),
    path('update_review/<str:slug>/' , views.update_review, name = 'update_review'),


]
