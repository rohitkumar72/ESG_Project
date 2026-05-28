from django.db import models
from normalization.models import NormalizedRecord

class AuditLog(models.Model):

    normalized_record = models.ForeignKey(
        NormalizedRecord,
        on_delete=models.CASCADE
    )

    field_name = models.CharField(max_length=100)

    old_value = models.TextField()

    new_value = models.TextField()

    changed_by = models.CharField(max_length=255)

    changed_at = models.DateTimeField(auto_now_add=True)
