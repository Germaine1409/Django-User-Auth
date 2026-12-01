from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import HealthCheckInForm
from .models import HealthCheckIn


def home(request):
    if request.user.is_authenticated:
        return redirect("checkin-list")
    return render(request, "checkins/home.html")


def signup(request):
    if request.user.is_authenticated:
        return redirect("checkin-list")
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your account is ready. Add your first check-in whenever you like.")
        return redirect("checkin-list")
    return render(request, "registration/signup.html", {"form": form})


@login_required
def checkin_list(request):
    entries = HealthCheckIn.objects.filter(user=request.user)
    return render(request, "checkins/checkin_list.html", {"entries": entries})


@login_required
def checkin_create(request):
    form = HealthCheckInForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        entry = form.save(commit=False)
        entry.user = request.user
        entry.save()
        messages.success(request, "Check-in saved.")
        return redirect("checkin-list")
    return render(request, "checkins/checkin_form.html", {"form": form, "title": "New check-in"})


@login_required
def checkin_detail(request, pk):
    entry = get_object_or_404(HealthCheckIn, pk=pk, user=request.user)
    return render(request, "checkins/checkin_detail.html", {"entry": entry})


@login_required
def checkin_update(request, pk):
    entry = get_object_or_404(HealthCheckIn, pk=pk, user=request.user)
    form = HealthCheckInForm(request.POST or None, instance=entry)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Check-in updated.")
        return redirect("checkin-detail", pk=entry.pk)
    return render(request, "checkins/checkin_form.html", {"form": form, "title": "Edit check-in"})


@login_required
def checkin_delete(request, pk):
    entry = get_object_or_404(HealthCheckIn, pk=pk, user=request.user)
    if request.method == "POST":
        entry.delete()
        messages.success(request, "Check-in deleted.")
        return redirect("checkin-list")
    return render(request, "checkins/checkin_confirm_delete.html", {"entry": entry})


@login_required
def moderator_checkins(request):
    if not request.user.has_perm("checkins.view_all_healthcheckins"):
        from django.core.exceptions import PermissionDenied
        raise PermissionDenied
    entries = HealthCheckIn.objects.select_related("user")
    return render(request, "checkins/moderator_list.html", {"entries": entries})
