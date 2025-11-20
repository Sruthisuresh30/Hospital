from django.contrib import admin
from .models import Appointment
from .models import Department, Doctor

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization', 'department', 'experience')
    list_filter = ('department',)
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    """Customizing the display and functionality of the Appointment model in the Admin."""
    
    list_display = (
        'patient_name', 
        'department', 
        'appointment_date', 
        'appointment_time', 
        'patient_phone', 
        'is_confirmed', 
        'booked_at'
    )
    
    list_filter = (
        'department', 
        'is_confirmed', 
        'appointment_date'
    )
    
    search_fields = (
        'patient_name', 
        'patient_phone', 
        'patient_email', 
        'reason'
    )
    
    list_editable = (
        'is_confirmed',
    )
    
    date_hierarchy = 'appointment_date'