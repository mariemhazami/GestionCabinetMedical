from django.contrib import admin
from AppointmentApp.models import Appointment
# Register your models here.
@admin.action(description='update selected appointments')
def confirmappointment(model, request, queryset):
    queryset.update(status='confirmed')
@admin.register(Appointment)
class AppointmentAdminPersonaliser(admin.ModelAdmin):
    actions = [confirmappointment]
    list_display = ('reason','status', 'appointment_date')
    list_filter = ('reason','status')
    list_per_page = 1
    list_editable = ('status', 'appointment_date')
    search_fields = ('reason', 'status')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = ( 

        ('rdv description',{'fields':("reason","status")}),
        ('rdv dates',{'fields':("appointment_date","duration_minutes")}),

    )