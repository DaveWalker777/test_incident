from django.db import models


class Incident(models.Model): # основная модель инцидента
    class Status(models.TextChoices):
        NEW = "new", "New"
        IN_PROGRESS = "in_progress", "In Progress"
        RESOLVED = "resolved", "Resolved"
        CLOSED = "closed", "Closed"

    class Source(models.TextChoices):
        OPERATOR = "operator", "Operator"
        MONITORING = "monitoring", "Monitoring"
        PARTNER = "partner", "Partner"

    description = models.TextField()
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.NEW
    )
    source = models.CharField(max_length=20, choices=Source.choices)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"#{self.id} {self.status}: {self.description[:30]}"


class IncidentStatusHistory(models.Model): # модель изменения статуса инцидента
    incident = models.ForeignKey(
        "Incident", on_delete=models.CASCADE, related_name="status_history"
    )
    old_status = models.CharField(max_length=20)
    new_status = models.CharField(max_length=20)
    changed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.changed_at:%Y-%m-%d %H:%M}] {self.old_status} → {self.new_status}"