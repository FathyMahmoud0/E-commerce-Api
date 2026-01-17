from django.contrib import admin
from .models import CustomUser


class CustomUserAdmin(admin.ModelAdmin):
    list_display=['first_name' , 'last_name' , 'email', 'username' , 'is_active']
    list_display_links = ['first_name' , 'last_name' , 'email', 'username' , 'is_active']
    
admin.site.register(CustomUser ,CustomUserAdmin )