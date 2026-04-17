from django.shortcuts import render
from rest_framework import viewsets, status, response
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from ..users import users_serializers
from rest_framework.permissions import IsAuthenticatedOrReadOnly
# Create your views here.
class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = users_serializers.MyTokenObtainPairSerializer
