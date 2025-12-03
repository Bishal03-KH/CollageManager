from django.urls import path, include
from rest_framework import routers
from .views import CollageViewSet, CourseViewSet

router = routers.DefaultRouter()
router.register(r'collage', CollageViewSet, basename='collage')
router.register(r'course', CourseViewSet, basename='course')

urlpatterns = [
    path('', include(router.urls)),
]
