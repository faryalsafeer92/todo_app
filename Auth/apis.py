from django.contrib.auth import get_user_model
from django.contrib.auth import authenticate, login as auth_login , logout as auth_logout
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from Auth.models import user
User=get_user_model()

@api_view(['POST'])
def signup(request):
    try:
        first_name = request.data.get("first_name")
        last_name = request.data.get("last_name")
        email = request.data.get('email')
        password = request.data.get('password')
        phone = request.data.get('phone')

        username = first_name+last_name

        if not first_name or not last_name or not email or not password:
            return Response({'error': 'All fields are required!'}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(username=username).exists():
            return Response({'error': 'Username already exists!'}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(email=email).exists():
            return Response({'error': 'Email already exists!'}, status=status.HTTP_400_BAD_REQUEST)

        user = User.objects.create_user(
            username=username,
            email=email,
            phone_number=phone,
            password=password
        )
        user.first_name= first_name
        user.last_name = last_name
        user.save()

        return Response({
            'message': 'User registered successfully!',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'phone_number': user.phone_number
            }
        }, status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@api_view(['POST'])
def login(request):
    username=request.data.get("username")
    password=request.data.get("password")
    try:
        user= authenticate(request = request, username= username,password=password)
        if user is not None:
            auth_login(request, user)
            return Response({"message":"Login successful"},status=status.HTTP_200_OK)
        else:
            return Response({"message":"Invalid credentials"},status=status.HTTP_401_UNAUTHORIZED)
    except User.DoesNotExist:
        return Response({"message":"User does not exist"},status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({"message":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    

@api_view(['GET'])
def check_user(request):
    if request.user.is_authenticated:
        return Response({"message": "You can access Api"},status=status.HTTP_200_OK)
    else:
        return Response({"message": "You can't access Api"},status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['POST'])
def logout_user(request):
    try:
        if request.user.is_authenticated:
            auth_logout(request)
        return Response({"message":"Logout successful"},status=status.HTTP_200_OK)
    except Exception as e:
        return Response({"message":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
