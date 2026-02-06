from django import forms

from doctors.models import DoctorProfile

class DoctorForm(forms.ModelForm):

    class Meta:

        model = DoctorProfile

        fields = ["name","specialization", "hospital", "consulted_date", "phone_number"]

