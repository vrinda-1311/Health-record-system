from django.db import models
from user_app.models import CustomUser
from doctors.models import DoctorProfile

# Create your models here.

class AppointmentModel(models.Model):

    patient = models.ForeignKey(CustomUser,on_delete=models.CASCADE)

    doctor = models.CharField(max_length=30)

    appointment_date = models.DateField()

    appointment_time = models.TimeField()

    status = models.CharField(max_length=30,
                              choices=[
                                  ("scheduled","scheduled"),
                                  ('completed','completed'),
                                  ('cancelled','cancelled')
                              ],
                              default="scheduled")
    
class Payment(models.Model):

    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE)

    order_id = models.CharField(max_length=30)

    amount = models.IntegerField()

    payment_id = models.CharField(max_length=50)

    signature = models.CharField(max_length=50)

    is_paid = models.BooleanField(default=False)

    created_At = models.DateTimeField(auto_now_add=True)

