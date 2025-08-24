from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import RegistrationForm, ServiceBookingForm, ProfileUpdateForm
from .models import ServiceBooking, CustomUser

@login_required
def profile(request):
    user_bookings = ServiceBooking.objects.filter(user=request.user).order_by('-date', '-time')
    return render(request, 'users/profile.html', {
        'user': request.user,
        'bookings': user_bookings
    })

@login_required
def profile_update(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Ваш профіль був успішно оновлений!')
            return redirect('profile')
    else:
        form = ProfileUpdateForm(instance=request.user)
    return render(request, 'users/profile_update.html', {'form': form})

@login_required
def services_booking(request):
    if request.method == 'POST':
        form = ServiceBookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()
            messages.success(request, 'Запис успішно створено!')
            return redirect('profile')
    else:
        form = ServiceBookingForm()
    return render(request, 'users/services_booking.html', {'form': form})

@login_required
def edit_booking(request, booking_id):
    booking = get_object_or_404(ServiceBooking, id=booking_id, user=request.user)
    if request.method == 'POST':
        form = ServiceBookingForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            messages.success(request, 'Запис успішно оновлено!')
            return redirect('profile')
    else:
        form = ServiceBookingForm(instance=booking)
    return render(request, 'users/edit_booking.html', {'form': form, 'booking': booking})

@login_required
def delete_booking(request, booking_id):
    booking = get_object_or_404(ServiceBooking, id=booking_id, user=request.user)
    if request.method == 'POST':
        booking.delete()
        messages.success(request, 'Запис успішно видалено!')
        return redirect('profile')
    return render(request, 'users/confirm_delete.html', {'booking': booking})

def customlogin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Невірне ім\'я користувача або пароль')
    return render(request, 'login.html')

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Реєстрація успішна!')
            return redirect('home')
    else:
        form = RegistrationForm()
    return render(request, 'register.html', {'form': form})