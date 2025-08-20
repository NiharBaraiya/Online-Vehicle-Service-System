from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.timezone import now

class CustomUser(models.Model): 
    username = models.CharField(max_length=150, unique=True, default="user")
    phone = models.CharField(max_length=15, unique=True)
    address = models.TextField(blank=True)
    email = models.EmailField(unique=True, default="user@gmail.com")
    is_mechanic = models.BooleanField(default=False)
    is_customer = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=now)


    def __str__(self):
        return self.username



class Garage(models.Model):
    owner=models.CharField(max_length=200)
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=255)
    contact = models.CharField(max_length=15)
    rating = models.FloatField(default=0.0)



    def __str__(self):
        return self.name

class Service(models.Model):
    garage = models.ForeignKey(Garage, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()


    def __str__(self):
        return self.name

class Booking(models.Model):
    
    
    user=models.CharField(max_length=120)
    service = models.ForeignKey(Service, on_delete=models.CASCADE, null=True, default=1)

    date = models.DateTimeField(default=now)
    scheduled_date = models.DateTimeField()



    status = models.CharField(max_length=20, choices=[
        ('Pending', 'Pending'), 
        ('Completed', 'Completed')
    ], default='Pending')

    def __str__(self):
        return f"Booking {self.id}"

class Payment(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateTimeField(default=now)


    method = models.CharField(max_length=20, choices=[
        ('Cash', 'Cash'),
        ('Card', 'Card'),
        ('Check', 'Check'),
        ('UPI', 'UPI'), 
        ('Google Pay', 'Google Pay'),
        ('PayPal', 'PayPal'),
        
], default='Cash')
    success = models.BooleanField(default=False)





    def __str__(self):
        return f"Payment {self.id}"
from django.shortcuts import render, redirect
def payment_list(request):
    payments = Payment.objects.all()  # Fetch all payments
    return render(request, "payment_list.html", {"payments": payments})
class ContactMessage(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"Message from {self.name} - {self.email}"
class Review(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    garage = models.ForeignKey(Garage, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField()
    

    def __str__(self):
        return f"Review by {self.user.username}"

class UserProfile(models.Model):
    user = models.CharField(max_length=255)
    phone = models.CharField(max_length=15, unique=True)
    address = models.TextField(blank=True)
    USERNAME_FIELD = 'user'  
    REQUIRED_FIELDS = ['email']  


    def __str__(self):
        return self.user.username