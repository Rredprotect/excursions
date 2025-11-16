from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, HttpRequest, HttpResponseRedirect, HttpResponsePermanentRedirect, JsonResponse
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.urls import reverse_lazy

from .models import Excursion, Booking
from .forms import BookingForm, ContactForm


def index(request: HttpRequest) -> HttpResponse:
    """Главная страница со списком экскурсий"""
    excursions = Excursion.objects.filter(is_active=True).order_by('-created_at')
    return render(request, 'excursions/index.html', {'excursions': excursions})


def about(request: HttpRequest) -> HttpResponse:
    """Страница о нас"""
    return render(request, 'excursions/about.html')


def contact(request: HttpRequest) -> HttpResponse:
    """Страница контактов с формой обратной связи"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Здесь можно добавить отправку email
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']
            
            # Отправка email (настройте SMTP в settings.py)
            try:
                send_mail(
                    f'Новое сообщение с сайта: {subject}',
                    f'Имя: {name}\nEmail: {email}\n\nСообщение:\n{message}',
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.ADMIN_EMAIL],
                    fail_silently=False,
                )
                messages.success(request, 'Ваше сообщение успешно отправлено!')
            except Exception as e:
                messages.error(request, 'Произошла ошибка при отправке сообщения. Пожалуйста, попробуйте позже.')
            
            return redirect('excursions:contact')
    else:
        form = ContactForm()
    
    return render(request, 'excursions/contact.html', {'form': form})


def excursion_detail(request: HttpRequest, pk: int) -> HttpResponse:
    """Детальная страница экскурсии"""
    excursion = get_object_or_404(Excursion, pk=pk, is_active=True)
    return render(request, 'excursions/excursion_detail.html', {'excursion': excursion})


def booking_create(request: HttpRequest, pk: int) -> HttpResponse:
    """Создание бронирования экскурсии"""
    excursion = get_object_or_404(Excursion, pk=pk, is_active=True)
    
    if request.method == 'POST':
        form = BookingForm(request.POST, excursion=excursion)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.excursion = excursion
            booking.save()
            
            # Отправка уведомления администратору
            try:
                send_mail(
                    f'Новое бронирование: {excursion.title}',
                    f'Имя: {booking.name}\n'
                    f'Email: {booking.email}\n'
                    f'Телефон: {booking.phone}\n'
                    f'Количество участников: {booking.participants_count}\n'
                    f'Дата: {booking.booking_date}\n'
                    f'Общая стоимость: {booking.total_price} руб.',
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.ADMIN_EMAIL],
                    fail_silently=False,
                )
                messages.success(request, 'Ваша заявка на бронирование принята! Мы свяжемся с вами в ближайшее время.')
            except Exception as e:
                messages.success(request, 'Ваша заявка на бронирование принята! Мы свяжемся с вами в ближайшее время.')
            
            return redirect('excursions:excursion_detail', pk=excursion.pk)
    else:
        form = BookingForm(excursion=excursion)
    
    return render(request, 'excursions/booking_form.html', {
        'form': form,
        'excursion': excursion
    })


