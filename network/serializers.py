from rest_framework import serializers
from .models import NetworkNode, Product, Employee


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = "__all__"


class NetworkNodeSerializer(serializers.ModelSerializer):
    products = ProductSerializer(many=True, read_only=True)
    epmloyees = EmployeeSerializer(many=True, read_only=True)
    level = serializers.ReadOnlyField()

    class Meta:
        model = NetworkNode
        fields = "__all__"

