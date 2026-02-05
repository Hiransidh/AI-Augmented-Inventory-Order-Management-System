from django.shortcuts import render
from rest_framework import generics, permissions
from .serializers import RegisterSerializer
from .models import User
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from .permissions import IsAdmin, IsManager


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
    
class MeView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        return Response({
            "email": request.user.email,
            "role": request.user.role
        })
        
class AdminOnlyView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        return Response({"message": "Admin access granted."})
    
class ManagerOnlyView(APIView):
    permission_classes = [IsAuthenticated, IsManager]
    
    def get(self, request):
        return Response({"message": "Manager/Admin access granted."})