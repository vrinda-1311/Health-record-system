from django.core.management.base import BaseCommand
from datetime import datetime
from reminder.models import Reminder
from reminder.views import send_whatsapp_message

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        now = datetime.now()
        today = now.date()

        reminders = Reminder.objects.filter(
            reminder_date=today,
            reminder_time__hour=now.hour,
            reminder_time__minute=now.minute,
            is_active=True,
            is_sent=False
        )

        for reminder in reminders:
            message = (
                f"⏰ {reminder.reminder_type.upper()} REMINDER\n\n"
                f"{reminder.title}\n\n"
                f"{reminder.message}"
            )

            send_whatsapp_message(reminder.whatsapp_number, message)
            reminder.is_sent = True
            reminder.save()
