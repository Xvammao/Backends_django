from django.shortcuts import render
from rest_framework import viewsets, status, response
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from .. import models
from .libros_serializers import Bookserializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class BookViewset(viewsets.ModelViewSet):
    queryset = models.Book.objects.all()
    serializer_class = Bookserializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def list(self, request, *args, **kwargs):
        response = super().list(request, *args, **kwargs)
        return Response({'Libros': response.data})