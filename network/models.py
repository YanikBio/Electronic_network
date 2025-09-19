from django.db import models

# Create your models here.
class NetworkNode(models.Model):

    TYPE_CHOICES = [
        ('Factory', 'Завод'),
        ('Distributor', 'Дистрибьютор'),
        ('DealerCenter', 'Диллерский центр'),
        ('LargeRetail', 'Крупная розничная сеть'),
        ('IndividualEntrepreneur', 'Индивидуальный предприниматель')
    ]

    type = models.CharField(max_length=255, choices=TYPE_CHOICES, verbose_name='Тип звена')
    name = models.CharField(max_length=255, verbose_name='Название')
    email = models.EmailField(verbose_name='Электронная почта')

    country = models.CharField(max_length=100, verbose_name='Страна')
    city = models.CharField(max_length=100, verbose_name='Город')
    street = models.CharField(max_length=100, verbose_name='Улица')
    house_number = models.CharField(max_length=10, verbose_name='Номер дома')

    # connection with supplier
    supplier = models.ForeignKey(
        'self', 
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='children',
        verbose_name='Поставщик'
    )
 
    debt = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default= 0.00,
        verbose_name='Задолженность перед поставщиком'
    )

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Время создания')

    # circuit level
    @property
    def level(self):
        if self.supplier is None:
            return 0
        return self.supplier.level + 1
    
    def __str__(self):
        return f"{self.get_type_display()}: {self.name}"
    
    class Meta:
        verbose_name = 'Звено сети'
        verbose_name_plural = 'Звенья сети'

#########################################################################

class Product(models.Model):
    name = models.CharField(max_length=255, verbose_name='Название')
    model = models.CharField(max_length=255, verbose_name='Продукт')
    release_date = models.DateField(verbose_name='Дата выхода продукта')

    node = models.ForeignKey(
        NetworkNode,  # важно!!!
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name='Звуно сети'
    )

    def __str__(self):
        return f"{self.name} ({self.model})"
    
    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"

#########################################################################

class Employee(models.Model):
    first_name = models.CharField(max_length=255, verbose_name='Имя')
    second_name = models.CharField(max_length=255, verbose_name='Фамилия')
    position = models.CharField(max_length=255, verbose_name='Должность')
    
    node = models.ForeignKey(
        NetworkNode, 
        on_delete=models.CASCADE,
        related_name='employees',
        verbose_name='Звено сети'
    )

    def __str__(self):
        return f"{self.first_name} {self.second_name} - {self.position}"
    
    class Meta:
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'
