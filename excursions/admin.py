from django.contrib import admin
from .models import Excursion, Booking


@admin.register(Excursion)
class ExcursionAdmin(admin.ModelAdmin):
    """Админ-панель для управления экскурсиями"""
    list_display = [
        'title',
        'duration_hours',
        'price_per_person',
        'max_participants',
        'is_active',
        'created_at'
    ]
    list_filter = ['is_active', 'created_at', 'duration_hours']
    search_fields = ['title', 'description']
    list_editable = ['is_active', 'price_per_person']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'description', 'image')
        }),
        ('Детали экскурсии', {
            'fields': ('duration_hours', 'price_per_person', 'max_participants')
        }),
        ('Статус и даты', {
            'fields': ('is_active', 'created_at', 'updated_at')
        }),
    )


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    """Админ-панель для управления бронированиями"""
    list_display = [
        'name',
        'excursion',
        'participants_count',
        'booking_date',
        'status',
        'total_price',
        'created_at'
    ]
    list_filter = ['status', 'booking_date', 'created_at', 'excursion']
    search_fields = ['name', 'email', 'phone', 'excursion__title']
    list_editable = ['status']
    readonly_fields = ['created_at', 'total_price']
    
    fieldsets = (
        ('Информация о клиенте', {
            'fields': ('name', 'email', 'phone')
        }),
        ('Детали бронирования', {
            'fields': ('excursion', 'participants_count', 'booking_date', 'special_requests')
        }),
        ('Статус и стоимость', {
            'fields': ('status', 'total_price', 'created_at')
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('excursion')
