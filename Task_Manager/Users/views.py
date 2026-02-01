from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import CustomUser
from .serializers import RegisterSerializer, LoginSerializer
from django.contrib.auth.hashers import make_password, check_password
from mongoengine import NotUniqueError, DoesNotExist


class RegisterView(APIView):
    """User registration endpoint"""
    
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            try:
                data = serializer.validated_data
                # Check if user already exists
                if CustomUser.objects(username=data['username']):
                    return Response(
                        {"error": "Username already exists"},
                        status=status.HTTP_400_BAD_REQUEST
                    )
                if CustomUser.objects(email=data['email']):
                    return Response(
                        {"error": "Email already exists"},
                        status=status.HTTP_400_BAD_REQUEST
                    )
                
                # Hash the password before saving
                user = CustomUser(
                    username=data['username'],
                    email=data['email'],
                    password=make_password(data['password'])
                )
                user.save()
                return Response(
                    {"message": "User registered successfully"},
                    status=status.HTTP_201_CREATED
                )
            except Exception as e:
                return Response(
                    {"error": str(e)},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    """User login endpoint"""
    
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            try:
                username = serializer.validated_data['username']
                password = serializer.validated_data['password']
                
                user = CustomUser.objects(username=username).first()
                if user and check_password(password, user.password):
                    return Response(
                        {"message": "Login successful", "user_id": str(user.id)},
                        status=status.HTTP_200_OK
                    )
                return Response(
                    {"error": "Invalid credentials"},
                    status=status.HTTP_401_UNAUTHORIZED
                )
            except Exception as e:
                return Response(
                    {"error": str(e)},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
