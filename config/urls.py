from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("homepage.urls")),
    path("programs/", include("programs.urls")),
    path("licenses/", include("licenses.urls")),
]

handler404 = "homepage.views.page_not_found"
