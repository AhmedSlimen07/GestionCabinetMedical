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
    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ('Participants', {
            'fields': ('doctor', 'patient'),
        }),
        ('Rendez-vous', {
            'fields': ('appointment_date', 'duration_minutes', 'status', 'reason'),
        }),
        ('Ordonnance', {
            'fields': ('prescription',),
        }),
        ('Informations système', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    actions = ['confirm_appointments', 'cancel_appointments']

    @admin.action(description="Confirmer les rendez-vous sélectionnés")
    def confirm_appointments(self, request, queryset):
        count = queryset.update(status=Appointment.Status.CONFIRMED)
        self.message_user(request, f"{count} rendez-vous confirmé(s).")

    @admin.action(description="Annuler les rendez-vous sélectionnés")
    def cancel_appointments(self, request, queryset):
        count = queryset.update(status=Appointment.Status.CANCELLED)
        self.message_user(request, f"{count} rendez-vous annulé(s).")