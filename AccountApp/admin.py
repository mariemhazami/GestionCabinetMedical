from django.contrib import admin
from AccountApp.models import User, Doctor, Patient, Specialty
from AppointmentApp.models import Appointment
# Register your models here.
class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1
class DoctorAdmin(admin.ModelAdmin):
    inlines = [AppointmentStacked]

admin.site.register(User)
admin.site.register(Doctor, DoctorAdmin)
admin.site.register(Patient)
admin.site.register(Specialty)
