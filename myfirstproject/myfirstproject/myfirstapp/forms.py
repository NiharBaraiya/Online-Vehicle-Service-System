
from django import forms
from .models import CustomUser,Garage, Service, Booking, Payment, Review,UserProfile


from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser


class CustomUserForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = [
            'username',
            'phone',
            'address',
            'email',
            'is_mechanic',
            'is_customer',
            'is_admin',
            'is_staff',
            'is_superuser',
        ]
        permissions = [
            ("can_edit_services", "Can edit services"),
            ("can_delete_services", "Can delete services"),
            ("can_view_vehicles", "Can view vehicles"),
        ]


class GarageForm(forms.ModelForm):
    class Meta:
        model = Garage
        fields = [
            'owner',
            'name',
            'location',
            'contact',
            'rating',
        ]

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = [
            'garage',
            'name',
            'price',
            'description',
        ]

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            'user',
        
            'service',
            'date',
            'scheduled_date',
            'status',
        ]

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = [
            'booking',
            'amount',
            'method',
            'success',
        ]
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'message']
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = [
            'user',
            'garage',
            'rating',
            'comment',
        ]

class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=15, required=True)
    address = forms.CharField(widget=forms.Textarea, required=False)

    class Meta:
        model = UserProfile  # Using Django's built-in User model
        fields = ['user','email', 'phone', 'address', 'password1']
