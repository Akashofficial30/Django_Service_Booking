from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Vehicle, ServiceBooking
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth import logout
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import login as auth_login
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Vehicle, ServiceBooking
# from .models import Vehicle, Booking
from .models import Vehicle, ServiceBooking
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.shortcuts import render, get_object_or_404
from .models import ServiceBooking


# @login_required
# def dashboard(request):
#     bookings = ServiceBooking.objects.filter(user=request.user)
#     return render(request, 'dashboard.html', {'bookings': bookings})

@login_required
def add_vehicle(request):
    if request.method == 'POST':
        vehicle_no = request.POST.get('vehicle_no')
        model_name = request.POST.get('model_name')
        vehicle_type = request.POST.get('vehicle_type')
        if not all([vehicle_no, model_name, vehicle_type]):
            messages.error(request, 'All fields are required!')
            return redirect('add_vehicle')
        Vehicle.objects.create(
            user=request.user,
            vehicle_no=vehicle_no,
            model_name=model_name,
            vehicle_type=vehicle_type
        )
        messages.success(request, 'Vehicle added successfully!')
        return redirect('dashboard')
    return render(request, 'add_vehicle.html')

@login_required
def book_service(request):
    vehicles = Vehicle.objects.filter(user=request.user)

    # Hardcoded service options
    service_options = {
        '1': 'Oil Change',
        '2': 'Engine Repair',
        '3': 'Tire Replacement',
        '4': 'Car Wash'
    }

    if request.method == 'POST':
        vehicle_id = request.POST.get('vehicle')
        service_id = request.POST.get('service')
        date = request.POST.get('date')
        time = request.POST.get('time')

        if not all([vehicle_id, service_id, date, time]):
            messages.error(request, 'All fields are required!')
            return redirect('book_service')

        vehicle = Vehicle.objects.get(id=vehicle_id)
        service_name = service_options.get(service_id, 'Unknown')

        ServiceBooking.objects.create(
            user=request.user,
            vehicle=vehicle,
            service_type_name=service_name,
            booking_date=date,
            booking_time=time
        )
        messages.success(request, 'Service booked successfully!')
        return redirect('dashboard')

    return render(request, 'book_service.html', {'vehicles': vehicles, 'service_options': service_options})

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'login.html')


def custom_logout(request):
    logout(request)
    return render(request, 'logout.html')

def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not all([username, email, password, confirm_password]):
            messages.error(request, "All fields are required!")
            return redirect('signup')

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('signup')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Account created successfully! Please log in.")
        return redirect('login')

    return render(request, 'signup.html')

def home(request):
    # Handle Sign Up
    if request.method == 'POST' and 'signup_submit' in request.POST:
        username = request.POST.get('signup_username')
        email = request.POST.get('signup_email')
        password = request.POST.get('signup_password')
        confirm_password = request.POST.get('signup_confirm_password')

        if not all([username, email, password, confirm_password]):
            messages.error(request, "All Sign Up fields are required!")
        elif password != confirm_password:
            messages.error(request, "Passwords do not match!")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()
            messages.success(request, "Account created successfully! Please log in.")

    # Handle Login
    if request.method == 'POST' and 'login_submit' in request.POST:
        username = request.POST.get('login_username')
        password = request.POST.get('login_password')
        user = authenticate(request, username=username, password=password)
        if user:
            auth_login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'home.html')

# @login_required
# def dashboard(request):
    
#     bookings = ServiceBooking.objects.filter(user=request.user)
#     return render(request, 'dashboard.html', {'bookings': bookings})
@login_required
def dashboard(request):
    vehicles = Vehicle.objects.filter(user=request.user)
    bookings = ServiceBooking.objects.filter(user=request.user)
    
    completed_services = bookings.filter(status='Completed').count()
    pending_services = bookings.filter(status='Pending').count()

    context = {
        'vehicles': vehicles,
        'bookings': bookings,
        'completed_services': completed_services,
        'pending_services': pending_services,
    }
    return render(request, 'dashboard.html', context)


# from django.shortcuts import render, get_object_or_404
# from .models import ServiceBooking

def booking_detail(request, id):
    booking = get_object_or_404(ServiceBooking, id=id)
    return render(request, 'booking_detail.html', {'booking': booking})
