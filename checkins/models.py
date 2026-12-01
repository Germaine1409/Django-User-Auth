from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class HealthCheckIn(models.Model):
    MOODS = [("great", "Great"), ("good", "Good"), ("okay", "Okay"), ("low", "Low"), ("rough", "Rough")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="health_checkins")
    recorded_at = models.DateTimeField("date and time")
    mood = models.CharField(max_length=10, choices=MOODS)
    sleep_hours = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(24)])
    water_glasses = models.PositiveSmallIntegerField(null=True, blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(30)])
    activity_minutes = models.PositiveSmallIntegerField(null=True, blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(1440)])
    symptoms = models.CharField(max_length=200, blank=True, help_text="Optional. For example: headache or sore throat.")
    notes = models.TextField(blank=True, max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-recorded_at", "-created_at"]
        permissions = [("view_all_healthcheckins", "Can view all users' health check-ins")]

    def __str__(self):
        return f"{self.user} — {self.recorded_at:%Y-%m-%d %H:%M}"
