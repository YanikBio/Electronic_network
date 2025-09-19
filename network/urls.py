from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views


router = DefaultRouter()

router.register(r'nodes', views.NetworkNodeViewSet, basename='networknode')
router.register(r'products', views.ProductViewSet, basename='products')
router.register(r'employees', views.EmployeeViewSet, basename='employee')


urlpatterns = [
    path('', include(router.urls))
]