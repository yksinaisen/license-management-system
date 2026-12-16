from django.urls import path

from . import views

urlpatterns = [
    path("", views.licenses, name="licenses"),
    path("<int:license_id>/", views.license_detail, name="license_detail"),
]
