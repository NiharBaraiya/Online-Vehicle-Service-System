from django.contrib import admin

# Register your models here.
from .models import CustomUser,Garage, Service, Booking, Payment, Review
admin.site.register(CustomUser)

admin.site.register(Garage)
admin.site.register(Service)
admin.site.register(Booking)
admin.site.register(Payment)
admin.site.register(Review)