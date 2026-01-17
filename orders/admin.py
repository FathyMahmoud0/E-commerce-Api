from django.contrib import admin
from .models import Order,OrderItem



class OrderAdmin(admin.ModelAdmin):
    list_display = ['id' , 'user' , 'is_paid', 'total_price' ]
    list_display_links = ['id','user' ]
    
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['id' , 'product' , 'quantity' , 'price']
    list_display_links = ['id' ]
    

    
admin.site.register(Order,OrderAdmin)
admin.site.register(OrderItem,OrderItemAdmin)