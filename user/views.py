# from django.shortcuts import render, redirect
# from django.contrib.auth import login, logout, authenticate
# from django.contrib.auth.decorators import login_required
# from django.contrib import messages
# from . models import User
# from core.models import Course, Category, Enrollment
# from django.views.decorators.csrf import csrf_protect
# from django.contrib.auth import get_user_model

# User= get_user_model()

# def singup_view(request):
#     if request.method == 'GET':
#         if request.user.is_authenticated():
#             return redirect('deshboard') #url Name
#         return render(request, '')
#     elif request.method == 'POST':
#         first_name = request.POST.get('first_name')
#         last_name = request.POST.get('last_name')
#         username = request.POST.get('username')
#         email = request.POST.get('email')
#         password = request.POST.get('password')
#         password_confirm = request.POST.get('password_confirm')
    
#         role = request.POST.get('role')

#         if password != password:
#             messages.error(request, 'Passwords Do Not Match')
#             return render(request, '')
#         if User.objects.filter(username= username).exists():
#             messages.error(request, 'Username alreadly Exists!')
#             return render(request, '')
#         user = User.objects.create(
#             username = username,
#             email = email,
#             password = password,
#            # password_confirm= password_confirm,
#             first_name = first_name,
#             last_name = last_name,
#             role = role
#         )
#         login(request, user)
#         return redirect('deshboard')




from django.shortcuts import render
from rest_framework.response import  Response
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from .models import User
from .serializers import UserSerializer
@api_view(['GET', 'POST'])

def user_list_create(request):
    if request.method == 'GET':
        if not request.user.is_authenticated:
            return Response({'detail' : 'Authentication credentials were not provided'}, status=403)
        
        if request.user.role == 'admin':
            users = User.objects.all()
        else:
            users = User.objects.filter(id=request.user.id)
        serializer = UserSerializer(users, many = True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response (serializer.data, status=status.HTTP_201_CREATED)
        return Response (serializer.errors, status=status.HTTP_404_NOT_FOUND )
    

