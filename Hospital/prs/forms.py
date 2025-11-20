from django import forms
from .models import Appointment

class AppointmentForm(forms.ModelForm):
    """A form for patients to request an appointment."""

    # Enhance the date field with a widget for better UX (requires Bootstrap datepicker integration)
    appointment_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        initial=Appointment._meta.get_field('appointment_date').default
    )
    
    # Enhance the time field
    appointment_time = forms.TimeField(
        required=False,
        widget=forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'})
    )

    class Meta:
        model = Appointment
        fields = [
            'patient_name', 
            'patient_phone', 
            'patient_email', 
            'department', 
            'appointment_date', 
            'appointment_time', 
            'reason'
        ]
        # Adding Bootstrap classes to fields automatically
        widgets = {
            'patient_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Full Name'}),
            'patient_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+91XXXXXXXXXX'}),
            'patient_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Optional Email'}),
            'department': forms.Select(attrs={'class': 'form-select'}),
            'reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Briefly state your symptoms or reason for visit...'}),
        }
        labels = {
            'patient_name': 'Full Name',
            'patient_phone': 'Phone Number',
            'patient_email': 'Email Address (Optional)',
            'department': 'Consulting Department',
            'appointment_date': 'Preferred Date',
            'appointment_time': 'Preferred Time (Optional)',
            'reason': 'Reason for Visit',
        }