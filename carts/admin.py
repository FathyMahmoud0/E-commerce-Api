from django.contrib import admin
from .models import Cart,CartItem

class CartAdmin(admin.ModelAdmin):
    list_display = ['cart_id' , 'created_at']
    list_display_links = ['cart_id']
    

class CartItemAdmin(admin.ModelAdmin):
    list_display = ['cart' , 'product' , 'quantity']
    list_display_links = ['cart' ,'product']


admin.site.register(Cart,CartAdmin)
admin.site.register(CartItem,CartItemAdmin)