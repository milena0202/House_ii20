from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileListAPIView, UserProfileDetailAPIView, RegionViewSet, CityViewSet, DistrictViewSet,
                    PropertyListAPIView, PropertyDetailAPIView, PropertyImageViewSet, ReviewViewSet)
from rest_framework.routers import DefaultRouter, SimpleRouter

router = DefaultRouter()

router.register(f'Region', RegionViewSet)
router.register(f'City', CityViewSet)
router.register(f'District', DistrictViewSet)
router.register(f'PropertyImage', PropertyImageViewSet)
router.register(f'Review', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('users/', UserProfileListAPIView.as_view(), name='user_list'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('property/', PropertyListAPIView.as_view(), name='property_list'),
    path('property/<int:pk>/', PropertyDetailAPIView.as_view(), name='property_detail')
]