from django.shortcuts import render
from .models import Package, CustomTrip
from bookings.models import Booking
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404
from .models import Contact
from datetime import date

def home(request):
    packages = Package.objects.filter(is_featured=True)
    return render(request, "home.html", {"packages": packages})


def contact(request):
    success = False

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Save to database
        Contact.objects.create(
            name=name,
            email=email,
            message=message
        )

        success = True

    return render(request, 'contact.html', {'success': success})


def packages_view(request):
    packages = Package.objects.all()
    return render(request, "packages.html", {"packages": packages})


def destinations(request):
    success = False

    if request.method == "POST":
        CustomTrip.objects.create(
            destination=request.POST.get("destination"),
            days=request.POST.get("days"),
            passengers=request.POST.get("passengers"),
            travel_mode=request.POST.get("travel_mode"),
            requirements=request.POST.get("requirements"),
            places=request.POST.get("places"),
            email=request.POST.get("email"),
        )
        success = True

    return render(request, "destinations.html", {"success": success})


@login_required
def book_package(request, id):
    package = get_object_or_404(Package, id=id)

    if request.method == "POST":
        people = int(request.POST.get("people"))
        travel_date = request.POST.get("travel_date")

        # SAVE BOOKING
        Booking.objects.create(
            user=request.user,
            package=package,
            travel_date=travel_date,
            persons=people,
            total_amount=package.price * people
        )

        # SUCCESS MESSAGE
        return render(request, "booking_success.html")

    return render(request, "book_package.html", {
        "package": package
    })

def trip_detail(request, id):
    trip = UpcomingTrip.objects.get(id=id)
    return render(request, "trip_detail.html", {"trip": trip})


def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)

    return render(request, 'my_bookings.html', {
        'bookings': bookings,
        'today': date.today()
    })




def receipt(request, id):
    booking = get_object_or_404(Booking, id=id)

    if booking.status != "Confirmed":
        return render(request, "error.html", {
            "message": "Receipt available only after confirmation"
        })

    return render(request, "receipt.html", {"booking": booking})