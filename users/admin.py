from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser  # Імпортуємо вашу модель


# Створюємо клас для адміністративної панелі
class CustomUserAdmin(UserAdmin):
    # Поля, які будуть відображатися в списку користувачів
    list_display = ('username', 'email', 'first_name', 'last_name', 'phonenumber', 'is_staff')

    # Поля, за якими можна фільтрувати
    list_filter = ('is_staff', 'is_superuser', 'is_active')

    # Поля, які будуть відображатися на сторінці редагування користувача
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal Info', {'fields': ('first_name', 'last_name', 'email', 'phonenumber')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

    # Поля, які будуть відображатися на сторінці додавання нового користувача
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
            'username', 'email', 'password1', 'password2', 'first_name', 'last_name', 'phonenumber', 'is_staff',
            'is_active'),
        }),
    )

    # Поля, за якими можна шукати
    search_fields = ('username', 'email', 'first_name', 'last_name', 'phonenumber')

    # Порядок сортування
    ordering = ('username',)


# Реєструємо модель в адмінці
admin.site.register(CustomUser, CustomUserAdmin)