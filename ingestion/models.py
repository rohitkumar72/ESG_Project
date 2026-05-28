from django.db import models
from tenants.models import Tenant
# Create your models here.



# Tracks uploaded file metadata. Needed for: -- traceability, debugging, audit


class DataSource(models.Model):

    SOURCE_TYPE = [
    ('SAP_FUEL','SAP Fuel'),
    ('ELECTRICITY','Electricity'),
    ('TRAVEL','Travel'),
    ]

    STATUS_CHOICES = [
    ('UPLOADED', 'Uploaded'),
    ('PROCESSING', 'Processing'),
    ('COMPLETED', 'Completed'),
    ('FAILED', 'Failed'),
    ]

    tenant = models.ForeignKey(Tenant,on_delete=models.CASCADE)
    source_type = models.CharField(max_length=50,choices=SOURCE_TYPE)
    uploaded_by = models.CharField(max_length=255)
    upload_time = models.DateField(auto_now=True)

    original_filename = models.CharField(max_length=255)
    file_format =models.CharField(max_length=50)
    total_records = models.IntegerField(default=0)

 

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='UPLOADED'
        )

    def __str__(self):
        return self.original_filename
    

# Stores ORIGINAL untouched row  Because: parsers can fail  / transformations can be wrong / auditors need original proof

class RawRecord(models.Model):

    PARSE_STATUS = [
        ('SUCCESS', 'Success'),
        ('FAILED', 'Failed'),
        ('PARTIAL', 'Partial'),
    ]

    datasource = models.ForeignKey(
        DataSource,
        on_delete=models.CASCADE
    )

    row_number = models.IntegerField()

    raw_payload = models.JSONField()

    parse_status = models.CharField(
        max_length=20,
        choices=PARSE_STATUS,
        default='SUCCESS'
    )

    error_message = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Row {self.row_number}"