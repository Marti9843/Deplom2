from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.validators import RegexValidator, MinLengthValidator
from .models import CustomUser, ServiceBooking
from django.core.exceptions import ValidationError
from django.utils import timezone


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'phonenumber', 'email']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phonenumber': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'first_name': "Ім'я",
            'last_name': "Прізвище",
            'phonenumber': "Номер телефону",
            'email': "Email",
        }


class ServiceBookingForm(forms.ModelForm):
    subscription = forms.CharField(required=False, widget=forms.HiddenInput())
    DAY_CHOICES = [
        ('Monday', 'Понеділок'),
        ('Tuesday', 'Вівторок'),
        ('Wednesday', 'Середа'),
        ('Thursday', 'Четвер'),
        ('Friday', 'П\'ятниця'),
        ('Saturday', 'Субота'),
    ]

    FITNESS_CLASS_CHOICES = [
        ('Body Pump', 'Body Pump'),
        ('Zumba', 'Zumba'),
        ('Stretching', 'Розтяжка'),
        ('Strong NATION', 'Strong NATION'),
        ('MFR', 'МФР або міофасціальний реліз'),
        ('Tabata', 'Табата'),
    ]

    POOL_CLASS_CHOICES = [
        ('Individual', 'Індивідуальне тренування'),
        ('Group', 'Групові заняття'),
    ]

    YOGA_CLASS_CHOICES = [
        ('Morning Hatha', 'Хатха-йога (ранкове заняття)'),
        ('Day Hatha', 'Хатха-йога (денне заняття)'),
        ('Evening Hatha', 'Хатха-йога (вечірнє заняття)'),
    ]

    MASSAGE_CHOICES = [
        ('Classic', 'Класичний масаж'),
        ('Therapeutic', 'Лікувальний масаж'),
        ('Anti-cellulite', 'Антицелюлітний масаж'),
    ]

    TIME_SLOTS = [
        ('08:00', '08:00 – 09:30'),
        ('10:00', '10:00 – 11:30'),
        ('12:00', '12:00 – 13:30'),
        ('14:00', '14:00 – 15:30'),
        ('16:00', '16:00 – 17:30'),
        ('18:00', '18:00 – 19:30'),
    ]

    SUBSCRIPTION_CHOICES = [
        ('1', '1 тренування'),
        ('8', '8 тренувань (тільки для басейну)'),
        ('12', '12 тренувань'),
    ]

    service_type = forms.ChoiceField(
        choices=[
            ('fitness', 'Фітнес'),
            ('pool', 'Басейн'),
            ('yoga', 'Йога'),
            ('massage', 'Масаж'),
        ],
        widget=forms.Select(attrs={'class': 'form-select'}),
        label="Тип послуги"
    )

    class_type = forms.ChoiceField(
        choices=[],
        widget=forms.Select(attrs={'class': 'form-select'}),
        label="Тип заняття",
        required=False
    )

    day = forms.ChoiceField(
        choices=DAY_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label="День",
        required=False
    )

    time_slot = forms.ChoiceField(
        choices=TIME_SLOTS,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label="Час",
        required=False
    )

    subscription_type = forms.ChoiceField(
        choices=SUBSCRIPTION_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label="Тип абонементу",
        required=False
    )

    class Meta:
        model = ServiceBooking
        fields = ['service_type', 'class_type', 'trainer', 'subscription_type', 'day', 'time_slot']
        widgets = {
            'trainer': forms.HiddenInput(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'service_type' in self.data:
            try:
                service_type = self.data.get('service_type')
                if service_type == 'fitness':
                    self.fields['class_type'].choices = self.FITNESS_CLASS_CHOICES
                elif service_type == 'pool':
                    self.fields['class_type'].choices = self.POOL_CLASS_CHOICES
                elif service_type == 'yoga':
                    self.fields['class_type'].choices = self.YOGA_CLASS_CHOICES
                elif service_type == 'massage':
                    self.fields['class_type'].choices = self.MASSAGE_CHOICES
            except (ValueError, TypeError):
                pass

    def clean(self):
        cleaned_data = super().clean()
        service_type = cleaned_data.get('service_type')
        class_type = cleaned_data.get('class_type')

        if service_type == 'massage':
            # For massage, no subscription needed
            cleaned_data['subscription_type'] = None
        elif service_type == 'pool' and class_type == 'Individual':
            # For individual pool training, 1, 8 or 12 sessions
            if cleaned_data.get('subscription_type') not in ['1', '8', '12']:
                raise ValidationError(
                    {'subscription_type': 'Для індивідуальних занять у басейні оберіть 1, 8 або 12 тренувань'})
        else:
            # For all other services, 1 or 12 sessions
            if cleaned_data.get('subscription_type') not in ['1', '12']:
                raise ValidationError({'subscription_type': 'Оберіть 1 або 12 тренувань'})

        # Validate day and time based on service type
        if service_type in ['fitness', 'pool', 'yoga']:
            day = cleaned_data.get('day')
            time_slot = cleaned_data.get('time_slot')

            if not day or not time_slot:
                raise ValidationError("Будь ласка, оберіть день та час для обраного типу заняття")

            if service_type == 'fitness' and day not in ['Monday', 'Wednesday', 'Friday']:
                raise ValidationError({'day': 'Фітнес-заняття проводяться лише по понеділках, середах та п\'ятницях'})

            if service_type == 'pool' and day not in ['Tuesday', 'Thursday', 'Saturday']:
                raise ValidationError({'day': 'Заняття у басейні проводяться лише по вівторках, четвергах та суботах'})

        return cleaned_data


class RegistrationForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Ім'я"}),
        validators=[RegexValidator(r'^[a-zA-Zа-яА-Я\s]*$', 'Введіть коректне ім\'я')],
        label="Ім'я"
    )
    last_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Прізвище"}),
        validators=[RegexValidator(r'^[a-zA-Zа-яА-Я\s]*$', 'Введіть коректне прізвище')],
        label="Прізвище"
    )
    phonenumber = forms.CharField(
        max_length=15,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Номер телефону"}),
        validators=[RegexValidator(r'^\+?1?\d{9,15}$', 'Введіть коректний номер телефону')],
        label="Номер телефону"
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': "Email"}),
        label="Електронна пошта"
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': "Пароль"}),
        validators=[MinLengthValidator(7)],
        label="Пароль"
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': "Підтвердіть пароль"}),
        label="Підтвердіть пароль"
    )

    class Meta:
        model = CustomUser
        fields = ['username', 'first_name', 'last_name', 'phonenumber', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Ім'я користувача"}),
        }
        labels = {
            'username': "Ім'я користувача",
        }