from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator
from django.utils import timezone



class CustomUser(AbstractUser):
    phonenumber = models.CharField(max_length=15, blank=True, null=True, verbose_name='Номер телефону')
    username = models.CharField(max_length=150, unique=True, verbose_name='Ім\'я користувача')
    first_name = models.CharField(max_length=30, verbose_name='Ім\'я')
    last_name = models.CharField(max_length=150, verbose_name='Прізвище')
    email = models.EmailField(unique=True, verbose_name='Електронна пошта')
    password = models.CharField(max_length=128, validators=[MinLengthValidator(7)], verbose_name='Пароль')

    class Meta:
        verbose_name = 'Користувач'
        verbose_name_plural = 'Користувачі'

    def __str__(self):
        return self.username


class ServiceBooking(models.Model):
    SERVICE_CHOICES = [
        ('fitness', 'Фітнес-зал'),
        ('pool', 'Басейн'),
        ('yoga', 'Йога'),
        ('massage', 'Масаж'),
    ]

    LESSON_TYPE_CHOICES = [
        ('self', 'Самостійне тренування'),
        ('individual', 'Індивідуальне тренування'),
        ('group', 'Групові заняття'),
    ]

    SUBSCRIPTION_CHOICES = [
        ('single_full', '1 тренування (8:00-22:00)'),
        ('pack8_day', '8 тренувань (8:00-17:00)'),
        ('pack8_full', '8 тренувань (8:00-22:00)'),
        ('pack12_day', '12 тренувань (8:00-17:00)'),
        ('pack12_full', '12 тренувань (8:00-22:00)'),
        ('pack36_full', '36 тренувань (8:00-22:00)'),
        ('unlimited1_month_day', 'Безлімітний 1 місяць (8:00-17:00)'),
        ('unlimited1_month_full', 'Безлімітний 1 місяць (8:00-22:00)'),
        ('unlimited3_months_day', 'Безлімітний 3 місяці (8:00-17:00)'),
        ('unlimited3_months_full', 'Безлімітний 3 місяці (8:00-22:00)'),
        ('unlimited6_months_full', 'Безлімітний 6 місяців (8:00-22:00)'),
        ('unlimited12_months_full', 'Безлімітний 12 місяців (8:00-22:00)'),
    ]

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='bookings')
    service = models.CharField(max_length=50, choices=SERVICE_CHOICES, verbose_name='Послуга')
    lesson_type = models.CharField(max_length=50, choices=LESSON_TYPE_CHOICES, verbose_name='Тип заняття')
    subscription = models.CharField(max_length=50, choices=SUBSCRIPTION_CHOICES, blank=True, null=True,
                                    verbose_name='Тип абонементу')
    trainer = models.CharField(max_length=100, blank=True, null=True, verbose_name='Тренер')
    date = models.DateField(verbose_name='Дата')
    time = models.TimeField(verbose_name='Час')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Дата створення')

    class Meta:
        verbose_name = 'Запис на послугу'
        verbose_name_plural = 'Записи на послуги'
        ordering = ['-date', '-time']

    def __str__(self):
        return f"{self.user.username} - {self.get_service_display()} ({self.date} {self.time})"