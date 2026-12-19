from django.urls import path

from . import views

app_name = "licenses"

urlpatterns = [
    path("", views.licenses, name="list"),
    path("<int:license_id>/", views.license_detail, name="detail"),
]
