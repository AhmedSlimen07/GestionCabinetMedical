from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Doctor, Patient, Specialty, User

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

    def get_readonly_fields(self, request, obj=None):
        base = ('date_joined', 'last_login')
        return base + ('national_id',) if obj else base