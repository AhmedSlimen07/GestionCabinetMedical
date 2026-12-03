from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Doctor, Patient, Specialty, User
from AppointmentApp.models import Appointment


class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1
    fields = ('patient', 'appointment_date', 'duration_minutes', 'status', 'reason', 'prescription')
    show_change_link = True


class AppointmentTabular(admin.TabularInline):
    model = Appointment
    extra = 1
    fields = ('doctor', 'appointment_date', 'duration_minutes', 'status', 'reason', 'prescription')
    show_change_link = True


admin.site.register(User, UserAdmin)


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_display_links = ('id',)
    list_editable = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'username', 'first_name', 'last_name', 'email',
        'license_number', 'phone', 'get_specialties', 'is_active', 'date_joined',
    )
    list_display_links = ('id', 'username')
    list_editable = ('first_name', 'last_name', 'email', 'phone', 'is_active')
    list_filter = ('specialties', 'is_active', 'date_joined')
    search_fields = (
        'username', 'first_name', 'last_name', 'email',
        'license_number', 'phone', 'specialties__name',
    )
    ordering = ('last_name', 'first_name')
    filter_horizontal = ('specialties',)
    inlines = [AppointmentStacked]

    fieldsets = (
        ('Compte', {
            'fields': ('username', 'password'),
        }),
        ('Informations personnelles', {
            'fields': ('first_name', 'last_name', 'email', 'phone'),
        }),
        ('Informations professionnelles', {
            'fields': ('license_number', 'specialties'),
        }),
        ('Statut et dates', {
            'fields': ('is_active', 'date_joined', 'last_login'),
        }),
    )

    @admin.display(description='Spécialités')
    def get_specialties(self, obj):
        return ", ".join(s.name for s in obj.specialties.all())

    def get_readonly_fields(self, request, obj=None):
        base = ('date_joined', 'last_login')
        return base + ('license_number',) if obj else base


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'username', 'first_name', 'last_name', 'email',
        'national_id', 'phone', 'birth_date', 'is_active', 'date_joined',
    )
    list_display_links = ('id', 'username')
    list_editable = ('first_name', 'last_name', 'email', 'phone', 'birth_date', 'is_active')
    list_filter = ('birth_date', 'is_active', 'date_joined')
    search_fields = (
        'username', 'first_name', 'last_name', 'email',
        'national_id', 'phone',
    )
    ordering = ('last_name', 'first_name')
    inlines = [AppointmentTabular]

    fieldsets = (
        ('Compte', {
            'fields': ('username', 'password'),
        }),
        ('Informations personnelles', {
            'fields': ('first_name', 'last_name', 'email', 'phone', 'birth_date'),
        }),
        ('Identité', {
            'fields': ('national_id',),
        }),
        ('Statut et dates', {
            'fields': ('is_active', 'date_joined', 'last_login'),
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        base = ('date_joined', 'last_login')
        return base + ('national_id',) if obj else base