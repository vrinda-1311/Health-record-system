from django import forms
from .models import Reminder

class ReminderForm(forms.ModelForm):
    class Meta:
        model = Reminder
        fields = [
            "reminder_type",
            "title",
            "message",
            "reminder_date",
            "reminder_time",
            "whatsapp_number",
            "is_active",
        ]
