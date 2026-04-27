
from django.contrib import admin
from django.urls import path ,include
from tours.views import home
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name="home"),
    path('', include("tours.urls")),
    path('', include("accounts.urls")),
    path('', include("bookings.urls")),
    path('', include('tours.urls'))

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
