from django.contrib import admin
from .models import Vehicle, ServiceBooking  # Removed ServiceType

admin.site.register(Vehicle)
admin.site.register(ServiceBooking)
