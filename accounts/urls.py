from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [
    path("signup/", views.signup, name="signup"),
    path("approve/<uuid:token>/", views.approve_user, name="approve_user"),
    path("deny/<uuid:token>/", views.deny_user, name="deny_user"),
]
