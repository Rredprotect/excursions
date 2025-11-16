from django.urls import path

from excursions import views

app_name = 'excursions'

urlpatterns = [
    path("", views.index, name="index"),
    path("excursion/<int:pk>/", views.excursion_detail, name="excursion_detail"),
    path("booking/<int:pk>/", views.booking_create, name="booking_create"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    
    ]