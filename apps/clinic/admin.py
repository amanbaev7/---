from django.contrib import admin
from .models import Doctor, Clinic


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("full_name", "specialization", "experience_years", "is_active")
    list_filter = ("is_active", "specialization")
    search_fields = ("full_name",)

@admin.register(Clinic)
class ClinicAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "email")