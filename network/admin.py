from django.contrib import admin
from .models import NetworkNode, Product, Employee

from django.urls import reverse
from django.utils.html import format_html
from django.contrib import messages


# Register your models here.
@admin.action(description="Очистка задолженности")
def clear_debt(modeladmin, request, queryset):
    updated_count = queryset.update(debt=0.00)
    modeladmin.message_user(
        request, 
        f"{updated_count} объектов больше не имеют задолженности",
        messages.SUCCESS
    )


#########################################################

class ProductInLine(admin.TabularInline):
    model = Product
    extra = 1

class EmployessInLine(admin.TabularInline):
    model = Employee
    extra = 1


@admin.register(NetworkNode)
class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'city', 'debt', 'supplier', 'level')
    list_filter = ('type', 'city', 'country')
    inlines = [ProductInLine, EmployessInLine]
    actions = [clear_debt]


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'model', 'release_date', 'node')

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'second_name', 'position', 'node')