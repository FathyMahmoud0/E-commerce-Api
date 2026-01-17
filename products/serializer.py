from rest_framework import serializers
from .models import Category,Product,Review



class ProductListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['name' , 'price' , 'image' ,'slug']
        
class ProductDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
        
        
        
class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['name' , 'image' ,'slug']
        
class CategoryDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'
class ProductReview(serializers.ModelSerializer):
    product = ProductDetailSerializer(read_only=True)
    class Meta:
        model = Review
        fields = ['id' , 'user' , 'product' , 'rating' , 'comment']