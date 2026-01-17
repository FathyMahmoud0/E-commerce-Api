from django.contrib import admin
from .models import Product,Category,Review



class ProductAdmin(admin.ModelAdmin):
    list_display = ['id' , 'name' , 'category', 'price' , 'stock']
    list_display_links = ['id','name' ]
    
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id' , 'name']
    list_display_links = ['id','name' ]
    
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['id' , 'user' , 'product', 'rating' , 'comment']
    list_display_links = ['id','rating' ]   
    
admin.site.register(Product,ProductAdmin)
admin.site.register(Category,CategoryAdmin)
admin.site.register(Review,ReviewAdmin)
