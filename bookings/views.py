
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from tours.models import Package
from .models import Booking
from .forms import BookingForm
from datetime import date




@login_required
def book_package(request, package_id):
    package = get_object_or_404(Package, id=package_id, is_active=True)

    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            persons = form.cleaned_data["persons"]
            total_amount = persons * package.price

            booking = form.save(commit=False)
            booking.user = request.user
            booking.package = package
            booking.total_amount = total_amount
            booking.status = 'Confirmed'
            booking.save()

            return redirect("my_bookings")
    else:
        form = BookingForm()

    return render(request, "book_package.html", {"package": package, "form": form})


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-id')
    bookings = Booking.objects.filter(user=request.user)

    context = {
        'bookings': bookings,
        'today': date.today()
    }

    return render(request, "my_bookings.html", {"bookings": bookings})


@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    booking.status = "Cancelled"
    booking.save()
    return redirect("my_bookings")



