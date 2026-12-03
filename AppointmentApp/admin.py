from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'doctor', 'patient', 'appointment_date',
        'duration_minutes', 'status', 'reason', 'prescription',
        'created_at', 'updated_at',
    )
    list_display_links = ('id',)

    # Modifiables directement dans la liste
    list_editable = (
        'doctor', 'patient', 'appointment_date',
        'duration_minutes', 'status', 'reason',
    )

    list_filter = (
        'status', 'doctor', 'doctor__specialties', 'patient',
        'appointment_date', 'duration_minutes', 'created_at', 'updated_at',
    )
    search_fields = (
        'reason', 'status',
        'doctor__first_name', 'doctor__last_name', 'doctor__username',
        'doctor__license_number', 'doctor__phone',
        'patient__first_name', 'patient__last_name', 'patient__username',
        'patient__national_id', 'patient__phone',
    )
    ordering = ('appointment_date',)
    date_hierarchy = 'appointment_date'
    list_per_page = 20