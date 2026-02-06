from django.db import models
from user_app.models import CustomUser
from doctors.models import DoctorProfile
# Create your models here.

class Labresult(models.Model):

    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE)

    test_name = models.CharField(max_length=200)

    test_date = models.DateField()

    result_value = models.CharField(max_length=200)

    normal_range = models.CharField(max_length=100,blank=True)

    report_file = models.FileField(upload_to="lab_reports/",null=True,blank=True)

    created_at = models.DateField(auto_now_add=True)

    