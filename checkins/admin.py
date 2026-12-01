from django.contrib import admin
from .models import HealthCheckIn


@admin.register(HealthCheckIn)
class HealthCheckInAdmin(admin.ModelAdmin):
    list_display = ("user", "recorded_at", "mood", "created_at")
    list_filter = ("mood", "recorded_at")
    search_fields = ("user__username", "symptoms", "notes")
    readonly_fields = ("created_at", "updated_at")
