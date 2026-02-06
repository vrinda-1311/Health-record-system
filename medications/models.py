from django.db import models
from user_app.models import CustomUser

# Create your models here.

class Medications(models.Model):

    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE)

    medicine_name = models.CharField(max_length=100)

    dosage = models.CharField(max_length=100)

    frequency = models.CharField(max_length=100)

    start_date = models.DateField()

    end_date = models.DateField(null=True,blank=True)
