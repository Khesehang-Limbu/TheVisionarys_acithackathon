from django.urls import path

from apps.users.views import assessment_view

app_name = "users"


urlpatterns = [
    path("assesment/", assessment_view, name="assessment"),
]