from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Головна сторінка
    path('about/', views.about, name='about'),  # Сторінка "Про нас"
    path('contact/', views.contact, name='contact'),  # Сторінка "Контакти"

    path('gym/', views.gym_view, name='gym'),
    path('pool/', views.pool_view, name='pool'),
    path('yoga/', views.yoga_view, name='yoga'),
    path('massage/', views.massage_view, name='massage'),
]