from django import forms

from Medical_history.models import MedicalCondition,Allergydetails,Surgerydetails


class MedicalForm(forms.ModelForm):

    class Meta:

        model = MedicalCondition

        fields = ['condition_name','diagonsed_date','status']

class AllergyForm(forms.ModelForm):

    class Meta:

        model = Allergydetails


        fields = ['allergy_type','reaction','severity']

class SurgeryForm(forms.ModelForm):

    class Meta:

        model = Surgerydetails

        fields = ['surgery_name','surgery_date','hospital_name','surogen_name']

