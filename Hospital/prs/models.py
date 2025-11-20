from django.db import models
from django.utils import timezone

class Appointment(models.Model):
    """Model to store doctor appointment requests."""
    
    # Choices for Department
    DEPARTMENT_CHOICES = [
        ('ENT', 'ENT (Ear, Nose, Throat)'),
        ('CARDIO', 'Cardiology & Interventional Cardiology'),
        ('ONCO', 'PRS Karkinos - Oncology'),
        ('RENAL', 'Renal Transplant Unit'),
        ('CRIT', 'Critical Care'),
        ('DERM', 'Dermatology'),
        ('ENDO', 'Endocrinology'),
        ('GASTRo', 'Gastrology'),
        ('NEPHRO', 'Nephrology'),
        ('NEURO', 'Neurology'),
        ('OPHTHA', 'Ophthamology'),
        ('PULMON', 'Pulmonology'),
        ('PEDIT', 'Pediatric'),
        ('GYN', 'Gynecology'),
        ('ORTHO', 'Ortho'),
        ('GEN', 'General Medicine'),
        ('RAD', 'Radiology'),
        ('PSY', 'Psychiatric'),
        ('SURG', 'Surgery'),
        ('OTHER', 'Other / General'),
    ]

    patient_name = models.CharField(max_length=100)
    patient_phone = models.CharField(max_length=15)
    patient_email = models.EmailField(blank=True, null=True)
    
    department = models.CharField(
        max_length=50,
        choices=DEPARTMENT_CHOICES,
        default='OTHER'
    )
    
    appointment_date = models.DateField(default=timezone.now)
    appointment_time = models.TimeField(blank=True, null=True)
    
    reason = models.TextField(blank=True)
    is_confirmed = models.BooleanField(default=False)
    booked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['appointment_date', 'appointment_time']
        verbose_name = "Appointment Request"
        verbose_name_plural = "Appointment Requests"

    def __str__(self):
        return f"Appointment for {self.patient_name} with {self.department} on {self.appointment_date}"
class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='departments/', blank=True, null=True)

    def __str__(self):
        return self.name


class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='doctors')
    qualification = models.CharField(max_length=150, blank=True)
    experience = models.IntegerField(help_text="Years of experience", default=0)
    contact = models.CharField(max_length=15, blank=True)
    email = models.EmailField(blank=True)
    image = models.ImageField(upload_to='doctors/', blank=True, null=True)
    available_days = models.CharField(max_length=100, help_text="e.g. Mon - Fri", blank=True)
    available_time = models.CharField(max_length=100, help_text="e.g. 9 AM - 5 PM", blank=True)

    def __str__(self):
        return f"Dr. {self.name} ({self.specialization})"