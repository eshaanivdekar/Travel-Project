from django.db import models
from django.contrib.auth.models import User
from tours.models import Package



class Booking(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    package = models.ForeignKey(Package, on_delete=models.CASCADE)

    travel_date = models.DateField()
    persons = models.IntegerField()
    total_amount = models.IntegerField()

    status = models.CharField(
        max_length=20,
        choices=[
            ('Pending', 'Pending'),
            ('Confirmed', 'Confirmed'),
            ('Cancelled', 'Cancelled')
        ],
        default='Pending'
    )


    def __str__(self):
        return f"{self.user.username} - {self.package.name}"


class Payment(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)

    amount = models.IntegerField(0)
    payment_status = models.CharField(max_length=20, default="Pending")

    payment_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment - {self.booking.user.username}"



