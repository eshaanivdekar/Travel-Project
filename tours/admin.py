from django.contrib import admin
from .models import Package,  CustomTrip

from .models import Contact


admin.site.register(Package)

admin.site.register(CustomTrip)


admin.site.register(Contact)