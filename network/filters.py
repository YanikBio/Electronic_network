import django_filters
from django.db.models import Avg, F
from .models import NetworkNode, Product


class NetworkNodeFilter(django_filters.FilterSet):
    country = django_filters.CharFilter(field_name='country', lookup_expr='iexact')
    product_id = django_filters.ModelChoiceFilter(
        field_name='products__id',
        queryset=Product.objects.all(),
        label='Product ID'
    )

    class Meta:
        model = NetworkNode
        fields = ['country']  # Только реальные поля модели

class HighDebtFilter(django_filters.FilterSet):
    has_high_debt = django_filters.BooleanFilter(
        method='filter_high_debt',
        label='Задолженность выше средней'
    )

    class Meta:
        model = NetworkNode
        fields = []  # Пустой список, так как используем кастомное поле

    def filter_high_debt(self, queryset, name, value):
        if value:
            avg_debt = queryset.aggregate(avg=Avg('debt'))['avg'] or 0
            return queryset.filter(debt__gt=avg_debt)
        return queryset