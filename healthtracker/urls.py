from django.contrib import admin
from django.urls import include, path
from checkins.views import home, signup

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("accounts/signup/", signup, name="signup"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("checkins/", include("checkins.urls")),
]
