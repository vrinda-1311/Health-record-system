from django import forms
from medications.models import Medications

class MedicationForm(forms.ModelForm):

    class Meta:

        model = Medications

        fields = ['medicine_name','dosage','frequency','start_date','end_date']