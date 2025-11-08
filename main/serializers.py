from rest_framework import serializers
from .models import Incident, IncidentStatusHistory


class IncidentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Incident
        fields = ["id", "description", "status", "source", "created_at"]
        read_only_fields = ["id", "created_at"]


class IncidentStatusHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = IncidentStatusHistory
        fields = ["old_status", "new_status", "changed_at"]
