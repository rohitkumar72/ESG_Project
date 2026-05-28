from django.db import models

# Create your models here.
# Represents company/client.
class Tenant(models.Model):
    name = models.CharField(max_length=255)
    industry=models.CharField(max_length=255,blank=True,null=True)
    country=models.CharField(max_length=100,blank=True,null=True)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name
    
