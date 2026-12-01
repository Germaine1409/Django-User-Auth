from django import forms
from django.utils import timezone
from .models import HealthCheckIn


class HealthCheckInForm(forms.ModelForm):
    recorded_at = forms.DateTimeField(
        label="Date and time",
        input_formats=["%Y-%m-%dT%H:%M", "%Y-%m-%d %H:%M"],
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
    )

    class Meta:
        model = HealthCheckIn
        fields = ["recorded_at", "mood", "sleep_hours", "water_glasses", "activity_minutes", "symptoms", "notes"]
        widgets = {"notes": forms.Textarea(attrs={"rows": 4}), "symptoms": forms.TextInput()}

    def clean_recorded_at(self):
        value = self.cleaned_data["recorded_at"]
        if timezone.is_naive(value):
            value = timezone.make_aware(value, timezone.get_current_timezone())
        if value > timezone.now():
            raise forms.ValidationError("Choose a date and time that is not in the future.")
        return value

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("sleep_hours") is not None and cleaned["sleep_hours"] > 24:
            self.add_error("sleep_hours", "Sleep must be 24 hours or less.")
        return cleaned
