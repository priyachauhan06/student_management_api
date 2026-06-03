from rest_framework import viewsets
from .models import Student
from .serializers import StudentSerializer
from django.contrib.auth import authenticate, login, logout
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import RegisterSerializer

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

@api_view(['POST'])
def signup(request):

    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User Registered Successfully"})

    return Response(serializer.errors)


@api_view(['POST'])
def login_view(request):

    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(
        username=username,
        password=password
    )

    if user:
        login(request, user)
        return Response({"message": "Login Successful"})

    return Response({"message": "Invalid Credentials"})


@api_view(['POST'])
def logout_view(request):

    logout(request)

    return Response({"message": "Logout Successful"})