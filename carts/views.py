from django.shortcuts import render
from .models import CartItem,Cart
from rest_framework.decorators import api_view
from products.models import Product
from .serializer import CartSerializer,CartItemSerializer
from rest_framework.response import Response


@api_view(['POST'])
def add_to_cart(request):
    cart_id = request.data.get('cart_id')
    product_id = request.data.get('product_id')
    
    cart,created = Cart.objects.get_or_create(cart_id=cart_id)
    product = Product.objects.get(id = product_id)
    
    cart_item , create = CartItem.objects.get_or_create(cart = cart , product = product)
    cart_item.quantity = 1
    cart_item.product.stock-=1
    cart_item.save()
    
    serializer = CartSerializer(cart)
    
    return Response(serializer.data)


@api_view(['POST'])
def update_cartitem_quantity(request):
    
    cart_id = request.data.get('cart_id')
    product_id = request.data.get('product_id')
    new_quantity = request.data.get('new_quantity')
    
    cart= Cart.objects.get(cart_id=cart_id)
    product = Product.objects.get(id = product_id)
    
    cart_item = CartItem.objects.get(cart = cart , product = product)
    if new_quantity <= cart_item.product.stock:
        if new_quantity and int(new_quantity) > 0:
            cart_item.quantity = int(new_quantity)
            cart_item.save()
        elif int(new_quantity) <= 0:
            cart_item.delete() 
            return Response({"message": "Item removed"})
    else:
        return Response({"message": "out of stock "})
    serializer = CartItemSerializer(cart_item )
    
    return Response(serializer.data)
