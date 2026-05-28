from django.db import models
from tenants.models import Tenant
from ingestion.models import RawRecord


class NormalizedRecord(models.Model):
    REVIEW_STATUS =[
        ('PENDING','Pending'),
        ('APPROVED','Approved'),
        ('REJECTED','Rejevcted'),
    ]



    raw_record = models.ForeignKey(RawRecord,on_delete=models.CASCADE)

    tenant = models.ForeignKey(Tenant,on_delete=models.CASCADE)
    
    source_type = models.CharField(max_length=50)

    scope = models.CharField(max_length=50)

    category = models.CharField(max_length=100)

    activity_date = models.DateField(null=True,blank=True)

    quantity = models.FloatField()

    normalized_unit = models.CharField(max_length=50)

    emission_factor = models.FloatField(null=True,blank=True)

    co2e = models.FloatField(
        null=True,
        blank=True
    )

    currency = models.CharField(
        max_length=20,
        null=True,
        blank=True
    )

    review_status = models.CharField(
        max_length=20,
        choices=REVIEW_STATUS,
        default='PENDING'
    )

    created_at = models.DateTimeField(auto_now_add=True)