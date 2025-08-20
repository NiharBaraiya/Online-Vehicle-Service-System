from django.shortcuts import render, redirect, get_object_or_404
from .models import CustomUser,  Garage, Service, Booking, Payment, Review
from .forms import (
    CustomUserForm, GarageForm, ServiceForm,
    BookingForm, PaymentForm, ReviewForm,RegistrationForm
)
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
# @login_required(login)
def home(request):
    return render(request, "home.html")
  
def contact(request):
    return render(request, 'contact.html')


def about(request):
    return render(request, 'about.html')
# ----------------------------
# CustomUser CRUD Views
# ----------------------------
def customer_list(request):
    return render(request, 'customers.html')

def customuser_list(request):
    users = CustomUser.objects.all()
    return render(request, 'customuser_list.html', {'users': users})
def customer_create(request):
    if request.method == 'POST':
        form = CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('customer_list')  
    else:
        form = CustomUserForm()
    
    return render(request, 'customer_form.html', {'form': form})
def customuser_create(request):
    if request.method == 'POST':
        form = CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('customuser_list')  
    else:
        form = CustomUserForm()
    
    return render(request, 'customuser_form.html', {'form': form})

def customuser_update(request, pk):
    user = get_object_or_404(CustomUser, pk=pk)
    if request.method == 'POST':
        form = CustomUserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('customuser_list')
    else:
        form = CustomUserForm(instance=user)
    return render(request, 'customuser_form.html', {'form': form})

def customuser_delete(request, pk):
    user = get_object_or_404(CustomUser, pk=pk)
    if request.method == 'POST':
        user.delete()
        return redirect('customuser_list')
    return render(request, 'customuser_confirm_delete.html', {'user': user})

# ----------------------------
# Vehicle CRUD Views
# ----------------------------
def vehicle_list(request):
    vehicles = Vehicle.objects.all()
    return render(request, 'vehicle_list.html', {'vehicles': vehicles})

def vehicle_create(request):
    if request.method == 'POST':
        form = VehicleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('vehicle_list')
    else:
        form = VehicleForm()
    return render(request, 'vehicle_form.html', {'form': form})

def vehicle_update(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    if request.method == 'POST':
        form = VehicleForm(request.POST, instance=vehicle)
        if form.is_valid():
            form.save()
            return redirect('vehicle_list')
    else:
        form = VehicleForm(instance=vehicle)
    return render(request, 'vehicle_form.html', {'form': form})

def vehicle_delete(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    if request.method == 'POST':
        vehicle.delete()
        return redirect('vehicle_list')
    return render(request, 'vehicle_confirm_delete.html', {'vehicle': vehicle})

# ----------------------------
# Garage CRUD Views
# ----------------------------
def garage_list(request):
    garages = Garage.objects.all()
    return render(request, 'garage_list.html', {'garages': garages})

def garage_create(request):
    if request.method == 'POST':
        form = GarageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('garage_list')
    else:
        form = GarageForm()
    return render(request, 'garage_form.html', {'form': form})

def garage_update(request, pk):
    garage = get_object_or_404(Garage, pk=pk)
    if request.method == 'POST':
        form = GarageForm(request.POST, instance=garage)
        if form.is_valid():
            form.save()
            return redirect('garage_list')
    else:
        form = GarageForm(instance=garage)
    return render(request, 'garage_form.html', {'form': form})

def garage_delete(request, pk):
    garage = get_object_or_404(Garage, pk=pk)
    if request.method == 'POST':
        garage.delete()
        return redirect('garage_list')
    return render(request, 'garage_confirm_delete.html', {'garage': garage})

# ----------------------------
# Service CRUD Views
# ----------------------------
def service_list(request):
    services = Service.objects.all()
    return render(request, 'service_list.html', {'services': services})

def service_create(request):
    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('service_list')
    else:
        form = ServiceForm()
    return render(request, 'service_form.html', {'form': form})

def service_update(request, pk):
    service = get_object_or_404(Service, pk=pk)
    if request.method == 'POST':
        form = ServiceForm(request.POST, instance=service)
        if form.is_valid():
            form.save()
            return redirect('service_list')
    else:
        form = ServiceForm(instance=service)
    return render(request, 'service_form.html', {'form': form})

def service_delete(request, pk):
    service = get_object_or_404(Service, pk=pk)
    if request.method == 'POST':
        service.delete()
        return redirect('service_list')
    return render(request, 'service_confirm_delete.html', {'service': service})

# ----------------------------
# Booking CRUD Views
# ----------------------------
def booking_list(request):
    bookings = Booking.objects.all()
    return render(request, 'booking_list.html', {'bookings': bookings})
def booking_create(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Booking successfully saved!")
            return redirect("booking_list")  # Redirect to booking list after saving
        else:
            messages.error(request, "Error! Please check your input.")
    else:
        form = BookingForm()
    
    return render(request, "booking_form.html", {"form": form})


def booking_update(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if request.method == 'POST':
        form = BookingForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            return redirect('booking_list')
    else:
        form = BookingForm(instance=booking)
    return render(request, 'booking_form.html', {'form': form})

def booking_delete(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if request.method == 'POST':
        booking.delete()
        return redirect('booking_list')
    return render(request, 'booking_confirm_delete.html', {'booking': booking})

# ----------------------------
# Payment CRUD Views
# ----------------------------
def payment_list(request):
    payments = Payment.objects.all()
    return render(request, 'payment_list.html', {'payments': payments})

from django.shortcuts import render, redirect
from .models import Payment, Booking
from django.utils.timezone import now

def payment_create(request):
    if request.method == "POST":
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.date = now()  # Set the payment date
            payment.success = True  # Assume payment is successful
            payment.save()
            return redirect("payment_list")  # Redirect to payment list

    else:
        form = PaymentForm()

    return render(request, "payment_form.html", {"form": form})


def payment_delete(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        payment.delete()
        return redirect('payment_list')
    return render(request, 'payment_confirm_delete.html', {'payment': payment})
def payment_update(request, pk = None): 
    if pk is not None:
        payment = get_object_or_404(Payment, pk=pk)
        if request.method == "POST":
            form = PaymentForm(request.POST, instance=payment)
            if form.is_valid():
                form.save()
                return redirect('payment_list')
        else:
            form = PaymentForm(instance=payment)
    else:
        form = PaymentForm()
    return render(request, 'payment_form.html', {'form': form}) 

# ----------------------------
# Review CRUD Views
# ----------------------------
def review_list(request):
    reviews = Review.objects.all()
    return render(request, 'review_list.html', {'reviews': reviews})

def review_create(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('review_list')
    else:
        form = ReviewForm()
    return render(request, 'review_form.html', {'form': form})

def review_delete(request,pk):
    review = get_object_or_404(Review, pk=pk)
    if request.method == 'POST':
        review.delete()
        return redirect('review_list')
    return render(request,'review_confirm_delete.html', {'review': review})
def review_update(request, pk):
    review = get_object_or_404(Review, pk=pk)
    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            return redirect('review_list')
    else:
        form = ReviewForm(instance=review)
    return render(request, 'review_form.html', {'form': form}) 
def review_form(request):
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('review_list')
    else:
        form = ReviewForm()
    return render(request, 'review_form.html', {'form': form})

from .forms import ContactForm

def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()  # Save message to database
            return render(request, "contact.html", {"form": ContactForm(), "success": True})
    else:
        form = ContactForm()
    
    return render(request, "contact.html", {"form": form})

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required


def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")  
        else:
            messages.error(request, "Invalid Username or Password")
    
    return render(request, "login.html") 

def user_logout(request):
    logout(request)
    # messages.success(request, "Logged out successfully!")
    return redirect("login") 




from django.contrib.auth.decorators import permission_required


@permission_required("myfirstapp.can_edit_services", raise_exception=True)
def edit_service(request):
    return render(request, "Service_list.html")


def is_admin(user):
    return user.is_authenticated and user.is_admin 
from django.contrib.auth.decorators import login_required, user_passes_test
@login_required
def admin_dashboard(request):
    if request.user.is_superuser: 
        return render(request, "admin_dashboard.html") 
    else:
        return HttpResponse("Access Denied") 


def check_access(request):
    if request.user.is_authenticated: 
        if request.user.is_superuser: 
            return render(request, "admin_dashboard.html")  
        elif request.user.is_customer: 
            return render(request, "customer_dashboard.html")
        else:
            return HttpResponse("Access Denied") 
    else:
        return redirect("login")  
    



def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful. You can now log in.")
            return redirect("login")  # Ensure 'login' is the name of your login URL pattern
    else:
        form = RegistrationForm()
    return render(request, "register.html", {"form": form})