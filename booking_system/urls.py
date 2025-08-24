from django.contrib import admin
from django.urls import path, include  # Додаємо include для підключення URL-адрес додатків
from django.contrib.auth import views as auth_views

urlpatterns = [
    # URL-адреса для адмінки
    path('admin/', admin.site.urls),
    path('users/', include('users.urls')),
    path('pages/', include('pages.urls')),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
]