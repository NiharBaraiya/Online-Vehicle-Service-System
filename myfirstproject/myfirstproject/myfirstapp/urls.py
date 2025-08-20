from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    # Home Page

    path("", views.register, name="register"),
    path("logout/", views.user_logout, name="logout"),
    path("register/", views.register, name="register"),
    path('home/', views.home, name='home'),
    path("login/", views.user_login, name="login"),

    # ----------------------------
    # CustomUser URLs
    # ----------------------------
   
    path('customusers/', views.customuser_list, name='customuser_list'),
    path('customusers/create/', views.customuser_create, name='customuser_create'),
    path('customusers/update/<int:pk>/', views.customuser_update, name='customuser_update'),
    path('customusers/delete/<int:pk>/', views.customuser_delete, name='customuser_delete'),
   

    # ----------------------------
    # Vehicle URLs
    # ----------------------------
    path('vehicles/', views.vehicle_list, name='vehicle_list'),
    path('vehicles/create/', views.vehicle_create, name='vehicle_create'),
    path('vehicles/update/<int:pk>/', views.vehicle_update, name='vehicle_update'),
    path('vehicles/delete/<int:pk>/', views.vehicle_delete, name='vehicle_delete'),

    # ----------------------------
    # Garage URLs
    # ----------------------------
    path('garages/', views.garage_list, name='garage_list'),
    path('garages/create/', views.garage_create, name='garage_create'),
    path('garages/update/<int:pk>/', views.garage_update, name='garage_update'),
    path('garages/delete/<int:pk>/', views.garage_delete, name='garage_delete'),

    # ----------------------------
    # Service URLs
    # ----------------------------
    path('services/', views.service_list, name='service_list'),
    path('services/create/', views.service_create, name='service_create'),
    path('services/update/<int:pk>/', views.service_update, name='service_update'),
    path('services/delete/<int:pk>/', views.service_delete, name='service_delete'),

    # ----------------------------
    # Booking URLs
    # ----------------------------
    path('bookings/', views.booking_list, name='booking_list'),
    path('bookings/create/', views.booking_create, name='booking_create'),
    path('bookings/update/<int:pk>/', views.booking_update, name='booking_update'),
    path('bookings/delete/<int:pk>/', views.booking_delete, name='booking_delete'),

    # ----------------------------
    # Payment URLs
    # ----------------------------
    path('payments/', views.payment_list, name='payment_list'),
    path('payments/create/', views.payment_create, name='payment_create'),
    path('payments/delete/<int:pk>/', views.payment_delete, name='payment_delete'),
    path('payments/update/<int:pk>/', views.payment_update, name='payment_update'),
    


    # ----------------------------
    # Review URLs
    # ----------------------------
   path('reviews/', views.review_list, name='review_list'),         
    path('reviews/create/', views.review_create, name='review_create'),  
    path('reviews/update/<int:pk>/', views. review_update, name='review_update'),
     path('reviews/delete/<int:pk>/', views.review_delete, name='review_delete'),  
    path('review/', views.review_form, name='review_form'), 
     path('contact/', views.contact_view, name='contact'),
     path('about/', views.about, name='about'),  
    path('review/', views.review_form, name='review_form'),

    path("admin_dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("check_access/", views.check_access, name="check_access"),
  
]

