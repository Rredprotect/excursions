from django import forms
from django.core.validators import RegexValidator
from .models import Booking, Excursion


class BookingForm(forms.ModelForm):
    """Форма для бронирования экскурсии"""
    
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message="Номер телефона должен быть в формате: '+79991234567'"
    )
    
    phone = forms.CharField(
        validators=[phone_regex],
        max_length=17,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '+79991234567'
        })
    )
    
    booking_date = forms.DateField(
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )
    
    class Meta:
        model = Booking
        fields = [
            'name', 'email', 'phone', 'participants_count', 
            'booking_date', 'special_requests'
        ]
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите ваше имя'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'example@email.com'
            }),
            'participants_count': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'max': 50
            }),
            'special_requests': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Особые пожелания (необязательно)'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        self.excursion = kwargs.pop('excursion', None)
        super().__init__(*args, **kwargs)
        
        if self.excursion:
            self.fields['participants_count'].widget.attrs['max'] = self.excursion.max_participants
        
        for field in self.fields:
            self.fields[field].label = self._get_field_label(field)
    
    def _get_field_label(self, field_name):
        labels = {
            'name': 'Имя',
            'email': 'Email',
            'phone': 'Телефон',
            'participants_count': 'Количество участников',
            'booking_date': 'Дата экскурсии',
            'special_requests': 'Особые пожелания'
        }
        return labels.get(field_name, field_name.capitalize())
    
    def clean_participants_count(self):
        participants = self.cleaned_data.get('participants_count')
        if self.excursion and participants > self.excursion.max_participants:
            raise forms.ValidationError(
                f'Максимум участников для этой экскурсии: {self.excursion.max_participants}'
            )
        return participants


class ContactForm(forms.Form):
    """Форма обратной связи"""
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите ваше имя'
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'example@email.com'
        })
    )
    subject = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Тема сообщения'
        })
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 5,
            'placeholder': 'Ваше сообщение'
        })
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        labels = {
            'name': 'Имя',
            'email': 'Email',
            'subject': 'Тема',
            'message': 'Сообщение'
        }
        
        for field_name, field in self.fields.items():
            field.label = labels.get(field_name, field_name.capitalize())