from rest_framework import serializers
from .models import Collage,Course


class CollageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Collage
        fields = '__all__'
        
class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'        