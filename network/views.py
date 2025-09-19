from django.shortcuts import render
from rest_framework import viewsets

from .models import NetworkNode, Product, Employee
from .serializers import NetworkNodeSerializer, ProductSerializer, EmployeeSerializer
from .filters import NetworkNodeFilter, HighDebtFilter
from .permissions import IsActiveEmployee

from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

# Create your views here.
class NetworkNodeViewSet(viewsets.ModelViewSet):
    queryset = NetworkNode.objects.all()
    serializer_class = NetworkNodeSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['country']

    @action(detail=True, methods=['post'])
    def clear_debt(self, request, pk=None):
        node = self.get_object()
        node.debt = 0
        node.save()
        return Response({'status': 'dept cleared'})


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

##################################################################################

class NetworkNodeViewSet(viewsets.ModelViewSet):
    queryset = NetworkNode.objects.all()
    serializer_class = NetworkNodeSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = NetworkNodeFilter
    permission_classes = [IsActiveEmployee]

    @action(detail=False, methods=['get'], url_path='high-debt-stats')
    def high_debt_stats(self, request):
        filtered_qs = HighDebtFilter(request.GET, queryset=self.get_queryset()).qs
        serializer = self.get_serializer(filtered_qs, many=True)
        return Response(serializer.data)
    

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsActiveEmployee]


##################################################################################

def index(request):
    return render(request, 'network/index.html')


def contact(request):
    return render(request, 'network/contact.html')

