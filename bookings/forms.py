from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["travel_date", "persons"]
        widgets = {
            "travel_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "persons": forms.NumberInput(attrs={"class": "form-control", "min": 1}),
        }