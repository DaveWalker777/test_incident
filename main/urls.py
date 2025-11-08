from django.urls import path
from .views import (
    IncidentCreateView, IncidentListView, IncidentUpdateStatusView, IncidentHistoryView
)

urlpatterns = [
    path("", IncidentListView.as_view(), name="incident-list"),
    path("create/", IncidentCreateView.as_view(), name="incident-create"),
    path("<int:pk>/update-status/", IncidentUpdateStatusView.as_view(), name="incident-update"),
    path("<int:pk>/history/", IncidentHistoryView.as_view(), name="incident-history"),
]
