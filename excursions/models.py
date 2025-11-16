from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User


class Excursion(models.Model):
    """Модель для экскурсий"""
    title = models.CharField(max_length=200, verbose_name="Название экскурсии")
    description = models.TextField(verbose_name="Описание")
    duration_hours = models.DecimalField(
        max_digits=4,
        decimal_places=1,
        verbose_name="Продолжительность (часы)"
    )
    price_per_person = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        verbose_name="Цена за человека"
    )
    max_participants = models.PositiveIntegerField(
        verbose_name="Максимум участников"
    )
    image = models.ImageField(
        upload_to='excursions/',
        blank=True,
        null=True,
        verbose_name="Изображение"
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="Активна"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Дата обновления"
    )

    class Meta:
        verbose_name = "Экскурсия"
        verbose_name_plural = "Экскурсии"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('excursions:excursion_detail', kwargs={'pk': self.pk})


class Booking(models.Model):
    """Модель для бронирования экскурсий"""
    STATUS_CHOICES = [
        ('pending', 'Ожидает подтверждения'),
        ('confirmed', 'Подтверждено'),
        ('cancelled', 'Отменено'),
    ]

    excursion = models.ForeignKey(
        Excursion,
        on_delete=models.CASCADE,
        verbose_name="Экскурсия"
    )
    name = models.CharField(
        max_length=100,
        verbose_name="Имя клиента"
    )
    email = models.EmailField(
        verbose_name="Email"
    )
    phone = models.CharField(
        max_length=20,
        verbose_name="Телефон"
    )
    participants_count = models.PositiveIntegerField(
        verbose_name="Количество участников"
    )
    booking_date = models.DateField(
        verbose_name="Дата экскурсии"
    )
    special_requests = models.TextField(
        blank=True,
        verbose_name="Особые пожелания"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name="Статус"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата бронирования"
    )
    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Общая стоимость"
    )

    class Meta:
        verbose_name = "Бронирование"
        verbose_name_plural = "Бронирования"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.excursion.title}"

    def save(self, *args, **kwargs):
        # Автоматический расчет общей цены
        if self.excursion and self.participants_count:
            self.total_price = self.excursion.price_per_person * self.participants_count
        super().save(*args, **kwargs)
