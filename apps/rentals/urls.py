from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookRentalViewSet

router = DefaultRouter()
router.register(r'', BookRentalViewSet, basename='rental')

urlpatterns = [
    path('', include(router.urls)),
]
