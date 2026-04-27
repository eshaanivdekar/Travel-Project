from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('packages/', views.packages_view, name='packages'),
    path('destinations/', views.destinations, name='destinations'),
    path('book/<int:id>/', views.book_package, name='book_package'),
    path('trip/<int:id>/', views.trip_detail, name='trip_detail'),
    path('contact/', views.contact, name='contact'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('receipt/<int:id>/', views.receipt, name='receipt'),



]