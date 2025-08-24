from django.shortcuts import render

def home(request):
    return render(request, 'pages/home.html')  # Відображаємо головну сторінку

def about(request):
    return render(request, 'pages/about.html')  # Відображаємо сторінку "Про нас"

def contact(request):
    return render(request, 'pages/contact.html')  # Відображаємо сторінку "Контакти"

def register(request):
    return render(request, 'register.html')  # Відображаємо сторінку реєстрації

def login(request):
    return render(request, 'login.html')  # Відображаємо сторінку входу


def gym_view(request):
    return render(request, 'services/gym.html')

def pool_view(request):
    return render(request, 'services/pool.html')

def yoga_view(request):
    return render(request, 'services/yoga.html')

def massage_view(request):
    return render(request, 'services/massage.html')