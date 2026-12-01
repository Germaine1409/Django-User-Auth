from django.urls import path
from . import views

urlpatterns = [
    path("", views.checkin_list, name="checkin-list"),
    path("new/", views.checkin_create, name="checkin-create"),
    path("moderator/", views.moderator_checkins, name="moderator-checkins"),
    path("<int:pk>/", views.checkin_detail, name="checkin-detail"),
    path("<int:pk>/edit/", views.checkin_update, name="checkin-update"),
    path("<int:pk>/delete/", views.checkin_delete, name="checkin-delete"),
]
