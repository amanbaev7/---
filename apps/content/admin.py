from django.contrib import admin
from .models import Case, Review, VirtualTour


@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    list_display = ("title", "service", "doctor", "is_published", "created_at")
    list_filter = ("is_published", "service", "doctor")
    search_fields = ("title",)
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("patient_name", "rating", "is_published", "created_at")
    list_filter = ("is_published", "rating")
    search_fields = ("patient_name", "text")

@admin.register(VirtualTour)
class VirtualTourAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "created_at")
    list_filter = ("is_active",)