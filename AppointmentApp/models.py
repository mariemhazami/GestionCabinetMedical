from django.db import models
from django.core.validators import FileExtensionValidator
from AccountApp.models import Doctor, Patient
from django.core.exceptions import ValidationError
from django.utils import timezone
# Create your models here.
class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    date = models.DateTimeField()
    reason = models.TextField(max_length=255)
    prescription = models.FileField(max_length=255, blank=True,upload_to='prescriptions/',validators=[FileExtensionValidator(['pdf'],message="Le fichier doit être au format PDF.")],)
    class status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        CONFIRMED = 'confirmed', 'Confirmed'
        COMPLETED = 'completed', 'Completed'
    status = models.CharField(max_length=20, choices=status.choices, default=status.PENDING)
   # status=models.CharField(max_length=20, choices=[('pending', 'Pending'), ('confirmed', 'Confirmed'), ('completed', 'Completed')], default='pending')
    duration_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    doctor=models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
    patient=models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    appointment_date=models.DateTimeField(blank=False)
    def clean(self):
        modified_date=self._state.adding or(Appointment.objects.filter(pk=self.pk,appointment_date=self.appointment_date).exists())
        if self.appointment_date <= timezone.localdate():
            raise ValidationError("Appointment date cannot be in the past.")
    class Meta():
            ordering=['appointment_date']
            constraints=[
                models.UniqueConstraint(fields=['doctor', 'appointment_date'], name='unique_appointment_per_doctor',violation_error_message="This doctor already has an appointment at this date and time."),
            ]
    def __str__(self):
         return f"{self.reason}"
        