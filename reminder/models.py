from django.db import models

# Create your models here.
from user_app.models import CustomUser

class Reminder(models.Model):

    REMINDER_TYPE = (
        ("medication", "Medication"),
        ("appointment", "Appointment"),
    )

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    reminder_type = models.CharField(max_length=20, choices=REMINDER_TYPE)

    title = models.CharField(max_length=100)
    message = models.TextField()

    reminder_date = models.DateField()
    reminder_time = models.TimeField()

    whatsapp_number = models.CharField(max_length=15)

    is_sent = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
