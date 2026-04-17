from django.urls import path

from .views import approval_dashboard

urlpatterns = [
    path("", approval_dashboard, name="approval-dashboard"),
]
