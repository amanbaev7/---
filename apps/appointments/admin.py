from django.contrib import admin
from .models import WorkSchedule, TimeSlot, Appointment, QuickRequest


@admin.register(WorkSchedule)
class WorkScheduleAdmin(admin.ModelAdmin):
    list_display = ("doctor", "weekday", "start_time", "end_time", "slot_duration")
    list_filter = ("doctor", "weekday")


@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ("doctor", "date", "start_time", "end_time", "is_available")
    list_filter = ("doctor", "date", "is_available")
    search_fields = ("doctor__full_name",)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("patient_name", "doctor", "service", "status", "created_at")
    list_filter = ("status", "doctor")
    search_fields = ("patient_name", "phone", "patient_email")


@admin.register(QuickRequest)
class QuickRequestAdmin(admin.ModelAdmin):
    list_display = ("patient_name", "phone", "is_processed", "created_at")
    list_filter = ("is_processed",)
    search_fields = ("patient_name", "phone")