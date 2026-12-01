import django.core.validators
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [migrations.CreateModel(
        name="HealthCheckIn",
        fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("recorded_at", models.DateTimeField(verbose_name="date and time")),
            ("mood", models.CharField(choices=[("great", "Great"), ("good", "Good"), ("okay", "Okay"), ("low", "Low"), ("rough", "Rough")], max_length=10)),
            ("sleep_hours", models.DecimalField(blank=True, decimal_places=1, max_digits=4, null=True, validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(24)])),
            ("water_glasses", models.PositiveSmallIntegerField(blank=True, null=True, validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(30)])),
            ("activity_minutes", models.PositiveSmallIntegerField(blank=True, null=True, validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(1440)])),
            ("symptoms", models.CharField(blank=True, help_text="Optional. For example: headache or sore throat.", max_length=200)),
            ("notes", models.TextField(blank=True, max_length=1000)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("updated_at", models.DateTimeField(auto_now=True)),
            ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="health_checkins", to=settings.AUTH_USER_MODEL)),
        ],
        options={"ordering": ["-recorded_at", "-created_at"], "permissions": [("view_all_healthcheckins", "Can view all users' health check-ins")]},
    )]
