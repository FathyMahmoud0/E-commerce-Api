from django.db import models

from products.models import Product


class Cart(models.Model):
    
    cart_id = models.CharField(max_length=30,unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.cart_id
    
class CartItem(models.Model):
    
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE ,related_name='items')
    product = models.ForeignKey(Product,on_delete=models.CASCADE , related_name='item')
    quantity = models.PositiveIntegerField(default=1)
    
    def __str__(self):
        return f"{self.quantity} x {self.product.name}"