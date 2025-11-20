from django.shortcuts import render, redirect
from django.conf import settings
from twilio.rest import Client  # <-- Add this line
from .models import Department, Doctor
from .forms import AppointmentForm

# ---------------------- Basic Pages ----------------------

def index(request):
    return render(request, 'index.html')

def contact(request):
    return render(request, 'contact.html')

def service(request):
    return render(request, 'service.html')

# ---------------------- Appointment Booking ----------------------

def booking(request):
    """
    Handles appointment form submission.
    """
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            # Optionally, redirect to a 'success' page or the home page
            return redirect('index')
    else:
        form = AppointmentForm()

    context = {'form': form}
    return render(request, 'booking.html', context)

# ---------------------- Departments & Doctors ----------------------

def department_list(request):
    """
    Displays all departments.
    """
    departments = Department.objects.all()
    return render(request, 'departments.html', {'departments': departments})


def doctor_list(request):
    """
    Displays all doctors or filters by department (via ?department=ID)
    """
    department_id = request.GET.get('department')
    if department_id:
        doctors = Doctor.objects.filter(department_id=department_id)
    else:
        doctors = Doctor.objects.all()
    return render(request, 'doctors.html', {'doctors': doctors})
def weborders(request):
    return render(request, 'weborders.html')
def send_booking_sms(user_phone, appointment_id, date_time, doctor):
    client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
    message = f"Your appointment #{appointment_id} with {doctor} on {date_time} is confirmed."
    
    client.messages.create(
        body=message,
        from_=settings.TWILIO_PHONE_NUMBER,
        to=user_phone
    )