from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status as http_status
from .models import Incident, IncidentStatusHistory
from .serializers import IncidentSerializer, IncidentStatusHistorySerializer


class IncidentCreateView(generics.CreateAPIView): # post
    queryset = Incident.objects.all()
    serializer_class = IncidentSerializer


class IncidentListView(generics.ListAPIView): # get
    serializer_class = IncidentSerializer

    def get_queryset(self):
        queryset = Incident.objects.all().order_by("-created_at")
        status_param = self.request.query_params.get("status")
        if status_param:
            queryset = queryset.filter(status=status_param)
        return queryset


class IncidentHistoryView(generics.ListAPIView): # get аудит
    serializer_class = IncidentStatusHistorySerializer

    def get_queryset(self):
        incident_id = self.kwargs["pk"]
        return IncidentStatusHistory.objects.filter(incident_id=incident_id).order_by("-changed_at")


class IncidentUpdateStatusView(generics.UpdateAPIView): # patch
    queryset = Incident.objects.all()
    serializer_class = IncidentSerializer

    def patch(self, request, *args, **kwargs):
        try:
            incident = self.get_object()
        except Incident.DoesNotExist:
            return Response({"detail": "Not found."}, status=http_status.HTTP_404_NOT_FOUND)

        new_status = request.data.get("status")
        if new_status not in dict(Incident.Status.choices): # необязательно проверять, но необходимо для кастомного ответа
            return Response({"detail": "Invalid status."}, status=http_status.HTTP_400_BAD_REQUEST)

        old_status = incident.status
        if old_status == new_status:
            return Response({"detail": "Status unchanged."}, status=http_status.HTTP_400_BAD_REQUEST)

        incident.status = new_status
        incident.save()

        IncidentStatusHistory.objects.create(
            incident=incident,
            old_status=old_status,
            new_status=new_status
        )

        return Response(IncidentSerializer(incident).data)