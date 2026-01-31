from django.db import models

# Create your models here.
#будем тут собирать модели клиентов.
class Client(models.Model):
    GENDER_CHOICES = [
        ('Ч', 'Чоловіча'),
        ('Ж', 'Жіноча'),
    ]

    surname = models.CharField(max_length=200, verbose_name="Прізвище")
    firstname = models.CharField(max_length=200, verbose_name="Ім'я")
    lastname = models.CharField(max_length=200, blank=True, verbose_name="По-батькові")
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default='Ч')
    email = models.EmailField(blank=True, verbose_name="Електронна пошта")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Створено")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Оновлено")
    def __str__(self):
        return f"{self.surname} {self.firstname} {self.lastname}"

#---------------------------------------------------------------------------------------
#телефон
class Phone(models.Model):
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name="Клієнт",
                               related_name="client_phones")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Створено")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Оновлено")
    def __str__(self):
        return f"{self.phone}({str(self.client)})"
#----------------------------------------------------------------------------------------------
#Теперь база с адресами
class Address(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE,
                               related_name="client_addresses",
                               verbose_name="Адреси клієнта")
    country = models.CharField(max_length=100, verbose_name="Країна")
    region =  models.CharField(max_length=100, verbose_name="Область")
    area = models.CharField(max_length=100, verbose_name="Район", blank=True)
    street = models.CharField(max_length=255, verbose_name="Вулиця")
    building = models.CharField(max_length=20, verbose_name="Будинок/Корпус")
    apartment = models.CharField(max_length=20, blank=True, verbose_name="Квартира")
    entrance = models.CharField(max_length=10, blank=True, verbose_name="Під'їзд")
    room = models.CharField(max_length=10, blank=True, verbose_name="Кімната/Офіс")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Створено")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Оновлено")

    def __str__(self):
        return f"{self.street}, {self.building}, кв. {self.apartment}"
#--------------------------------------------------------------------------------------
#Фінансовий акаунт
class FinancialAccount(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name="Клієнт")
    balance = models.DecimalField(default=0, decimal_places=2, max_digits=10,
                                  verbose_name="Баланс на рахунку")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Створено")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Оновлено")

    def __str__(self):
        return f"{self.client} {self.balance}"
#----------------------------------------------------------------------------------------
from django.contrib.auth.models import AbstractUser
from django.db import models
class CustomUser(AbstractUser):
 created_at = models.DateTimeField(auto_now_add=True, verbose_name="Створено")
 updated_at = models.DateTimeField(auto_now=True, verbose_name="Оновлено")



