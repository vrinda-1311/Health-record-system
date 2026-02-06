from django.db import models

from user_app.models import CustomUser

# Create your models here.

class DoctorProfile(models.Model):

    user = models.OneToOneField(CustomUser,on_delete=models.CASCADE)

    name = models.CharField(max_length=20)

    specialization = models.CharField(max_length=100)

    hospital = models.CharField(max_length=200)

    consulted_date = models.DateField()

    phone_number = models.CharField(max_length=15)
