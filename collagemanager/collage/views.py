from django.shortcuts import render
from rest_framework import viewsets
from .models import Collage,Course
from .serializers import CollageSerializer,CourseSerializer


# Create your views here.
class CollageViewSet(viewsets.ModelViewSet):
    queryset = Collage.objects.all()
    serializer_class = CollageSerializer
    permission_classes = []
    
    
class CourseViewSet(viewsets.ModelViewSet):
    queryset = Collage.objects.all()
    serializer_class = CourseSerializer
    permission_classes = []    