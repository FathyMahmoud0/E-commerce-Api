from django.shortcuts import render
from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from rest_framework import status
from .serializer import RegistarSerializer,LoginSerializer , ChangePasswordSerializer , ResetPasswordSerializer
from .models import CustomUser
from django.contrib.auth import authenticate, login
from django.core.exceptions import ObjectDoesNotExist 
from django.contrib.auth import get_user_model
from rest_framework.permissions import IsAuthenticated


User = get_user_model()

@api_view(['POST'])
def registar(request):
    if request.method == 'POST':
        
        serializer = RegistarSerializer(data = request.data)
        
        if serializer.is_valid():
            serializer.save()
            
            return Response(
            {"message": "User created successfully."}, 
            status=status.HTTP_201_CREATED 
            )
            
        return Response(
        serializer.errors, 
        status=status.HTTP_400_BAD_REQUEST 
        )
    else :
        Response('not method post')
        
@api_view(['POST'])
def user_login(request):
    
    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
            
    email = serializer.validated_data['email']
    password = serializer.validated_data['password']
    
    try:
        user_instance = User.objects.get(email=email)
    except User.DoesNotExist:
        return Response(
            {"detail": "Invalid email or password."}, 
            status=status.HTTP_401_UNAUTHORIZED
        )   
    
    user = authenticate(
        request=request, 
        username=email, 
        password=password
    )
    
    if user is not None:
        if user.is_active:
            login(request, user)
            return Response(
                {"message": "Login successful.", "user_id": user.id}, 
                status=status.HTTP_200_OK
            )
        else:
            return Response(
                {"detail": "User account is disabled."}, 
                status=status.HTTP_403_FORBIDDEN
            )
    else:
        return Response(
            {"detail": "Invalid email or password."}, 
            status=status.HTTP_401_UNAUTHORIZED
        )
     
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password(request):
    serializer = ChangePasswordSerializer(data=request.data, context={'request': request})
    
    if serializer.is_valid():
        user = request.user
        new_password = serializer.validated_data['new_password']
        
        user.set_password(new_password)
        user.save()
        

        return Response(
            {"message": "Password updated successfully."}, 
            status=status.HTTP_200_OK
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def reset_password(request):
    

    serializer = ResetPasswordSerializer(data=request.data)

    if serializer.is_valid():
        email = serializer.validated_data['email']
        user = User.objects.get(email = email)
        if user:
            user.set_password(serializer.validated_data['new_password'])
            user.save()
            return Response('sucessfully changed password')
        else:
            return Response('not found user')
    
    
