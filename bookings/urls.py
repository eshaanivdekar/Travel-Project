from django.urls import path
from .views import book_package, my_bookings, cancel_booking
from . import views

urlpatterns = [
    path("book/<int:package_id>/", book_package, name="book_package"),
    path("my-bookings/", my_bookings, name="my_bookings"),
    path("cancel-booking/<int:booking_id>/", cancel_booking, name="cancel_booking"),

    ]
