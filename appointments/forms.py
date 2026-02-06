from django import forms

from appointments.models import AppointmentModel

class Apponitmentform(forms.ModelForm):

    class Meta:

        model = AppointmentModel

        fields = ['doctor','appointment_date','appointment_time','status']