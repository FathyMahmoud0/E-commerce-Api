from decimal import Decimal
from rest_framework import serializers
from .models import Cart,CartItem
from products.serializer import ProductListSerializer

class CartItemSerializer(serializers.ModelSerializer):
    product = ProductListSerializer(read_only = True)
    sub_total = serializers.SerializerMethodField()
    
    class Meta:
        model = CartItem
        fields = ['product' , 'quantity' , 'sub_total']
        
    def get_sub_total(self , cartitem):
        sub_total = int(cartitem.quantity ) * int(cartitem.product.price)
        return sub_total
        
class CartSerializer(serializers.ModelSerializer):
    cart_total = serializers.SerializerMethodField()
    items = CartItemSerializer(many=True, read_only=True)
    class Meta:
        model = Cart
        fields = ['cart_id' ,'items', 'cart_total']
        
    def get_cart_total(self,cart):
        items = cart.items.all()
        total =0
        for item in items:
          
            price = Decimal(str(item.product.price)) 
            qty = int(item.quantity)
        
            total += price * qty
           
        return total