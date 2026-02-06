from labresult.models import Labresult

from django import forms

class LabresultForm(forms.ModelForm):

    class Meta:

        model = Labresult

        fields = ["test_name","test_date","result_value","normal_range","report_file"]