from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    # Colonnes du tableau (chaque colonne est triable en cliquant sur son titre)
    list_display = (
        'id', 'doctor_name', 'patient_name', 'appointment_date',
        'duration_minutes', 'status', 'reason', 'prescription',
        'created_at', 'updated_at',
    )

    # Panneau de filtres à droite
    list_filter = (
        'status',
        'doctor',
        'doctor__specialties',   # filtrer par spécialité du médecin
        'patient',
        'appointment_date',
        'duration_minutes',
        'created_at',
        'updated_at',
    )

    # Barre de recherche (cherche dans tous ces champs à la fois)
    search_fields = (
        'reason', 'status',
        'doctor__first_name', 'doctor__last_name', 'doctor__username',
        'doctor__license_number', 'doctor__phone',
        'patient__first_name', 'patient__last_name', 'patient__username',
        'patient__national_id', 'patient__phone',
    )

    # Tri par défaut dans l'admin
    ordering = ('appointment_date',)

    # Navigation par année > mois > jour au-dessus de la liste
    date_hierarchy = 'appointment_date'

    list_per_page = 20

    @admin.display(description='Médecin', ordering='doctor__last_name')
    def doctor_name(self, obj):
        return str(obj.doctor)

    @admin.display(description='Patient', ordering='patient__last_name')
    def patient_name(self, obj):
        return str(obj.patient)