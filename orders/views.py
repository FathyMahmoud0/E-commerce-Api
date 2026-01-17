import decimal
from django.db import transaction
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Order, OrderItem
from products.models import Product 
from .serializer import OrderSerializer,OrderItemSerializer

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_order(request):
    data = request.data
    order_items_data = data.get('orderItems')

    if not order_items_data:
        return Response({'detail': 'No items provided'}, status=status.HTTP_400_BAD_REQUEST)

    try:
        with transaction.atomic():
            order = Order.objects.create(user=request.user, total_price=0)
            calculated_total = 0  

            for item_data in order_items_data:
                product_id = item_data.get('product_id')
                raw_quantity = item_data.get('quantity')

                try:
                    quantity = int(raw_quantity)
                    if quantity <= 0: raise ValueError
                except (TypeError, ValueError):
                    raise Exception(f"Invalid quantity for product ID {product_id}")

                try:
                    product = Product.objects.select_for_update().get(id=product_id)
                except Product.DoesNotExist:
                    raise Exception(f"Product with ID {product_id} does not exist.")

                if product.stock < quantity:
                    raise Exception(f"Product {product.name} is out of stock")

                product.stock -= quantity
                product.save()

                item_price = decimal.Decimal(product.price) * quantity
                calculated_total += decimal.Decimal(item_price)

                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=quantity,
                    price=product.price 
                )

            order.total_price = calculated_total 
            order.save()

            return Response({
                'detail': 'Order created successfully', 
                'order_id': order.id,
                'total_price': calculated_total
            }, status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated]) 
def list_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)