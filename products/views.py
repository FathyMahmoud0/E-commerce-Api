from django.shortcuts import render
from rest_framework.decorators import api_view,permission_classes
from .serializer import ProductDetailSerializer,ProductListSerializer,CategoryDetailSerializer,CategoryListSerializer,ProductReview
from .models import Product,Category,Review
from rest_framework.response import Response
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_community.vectorstores import FAISS
import os
from rest_framework import status
from django.db.models import Q
from rest_framework.permissions import IsAuthenticated




@api_view(["GET"])
def product_list(request):
    products = Product.objects.all()
    serializer = ProductListSerializer(products,many = True)
    return Response(serializer.data)



@api_view(["GET"])
def product_detail(request , slug):
    product = Product.objects.get(slug = slug)
    serializer = ProductDetailSerializer(product)
    return Response(serializer.data)


@api_view(["GET"])
def category_list(request):
    categories = Category.objects.all()
    serializer = CategoryListSerializer(categories,many = True)
    return Response(serializer.data)

@api_view(["GET"])
def category_detail(request , slug):
    category = Category.objects.get(slug = slug)
    serializer = CategoryDetailSerializer(category)
    return Response(serializer.data)



@api_view(['POST'])
@permission_classes([IsAuthenticated])
def review(request,slug):
    
    product = Product.objects.get(slug = slug)
    user = request.user
    
    rating = request.data.get('rating')
    comment = request.data.get('comment')
    
    if Review.objects.filter(user=user , product=product):
        return Response('you already review on this product')
    else:
        review = Review.objects.create(
            user = user,
            product = product,
            rating = rating,
            comment = comment
        )
        
        review.save()
        serializer = ProductReview(review)
        return Response(serializer.data)
    
    
    
@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_review(request,slug):
    
    product = Product.objects.get(slug = slug)
    user = request.user
    
    rating = request.data.get('rating')
    comment = request.data.get('comment')
    
    review = Review.objects.get(user=user , product=product)
    
    review.rating = rating
    review.comment = comment
    review.save()
    
    serializer = ProductReview(review)
    
    return Response(serializer.data)
    
 
 
    
    
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_review(request,slug):
        
    product = Product.objects.get(slug = slug)
    user = request.user
    review = Review.objects.get(user=user , product=product)
    if review:
        review.delete()
        return Response({'details': 'Deleted successfully'}, status=status.HTTP_204_NO_CONTENT)
    else:
        return Response({'details': 'Review not found'}, status=status.HTTP_404_NOT_FOUND)
    

@api_view(['GET'])
def search_products(request):
    query = request.query_params.get('q')
    category_id = request.query_params.get('category_id')
    min_price = request.query_params.get('min_price')
    max_price = request.query_params.get('max_price')

    products = Product.objects.all()

    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
    if category_id:
        products = products.filter(category_id=category_id)

    if min_price:
        products = products.filter(price__gte=min_price) 
    if max_price:
        products = products.filter(price__lte=max_price) 
        
    sort_by = request.query_params.get('sort', '')
    if sort_by == 'price_asc':
        products = products.order_by('price')
    elif sort_by == 'price_desc':
        products = products.order_by('-price')

    if not products.exists():
        return Response(
            {"message": "No products found matching your criteria."}, 
            status=status.HTTP_404_NOT_FOUND
        )
        
    serializer = ProductListSerializer(products, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


embeddings = OllamaEmbeddings(model="llama2")

vectorstore = None 

if os.path.exists("faiss_index_ollama"):
    try:
        vectorstore = FAISS.load_local(
            "faiss_index_ollama", 
            embeddings, 
            allow_dangerous_deserialization=True
        )
        print("AI Index loaded successfully.")
    except Exception as e:
        print(f"Warning: Could not load index despite folder existence: {e}")
else:
    print("Warning: FAISS index not found. Please run 'python manage.py index_products'.")

@api_view(['GET'])
def ai_search(request):
    if vectorstore is None:
        return Response(
            {"error": "AI Index is not ready. Please run 'python manage.py index_products' in terminal first."}, 
            status=status.HTTP_503_SERVICE_UNAVAILABLE
        )

    query = request.query_params.get('q', '')
    if not query:
        return Response({"error": "No query provided"}, status=400)

    try:
        # البحث
        docs = vectorstore.similarity_search(query, k=4)
        product_ids = [doc.metadata['product_id'] for doc in docs]
        products = Product.objects.filter(id__in=product_ids)
        
        # التوليد
        llm = ChatOllama(model="llama2", temperature=0)
        prompt = f"User asked: '{query}'. Suggest these products: {[p.name for p in products]} in Arabic."
        explanation = llm.invoke(prompt)

        serializer = ProductListSerializer(products, many=True)
        
        return Response({
            "ai_suggestion": explanation.content,
            "results": serializer.data
        })
    except Exception as e:
        return Response({"error": str(e)}, status=500)






