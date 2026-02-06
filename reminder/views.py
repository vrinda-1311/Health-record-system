from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from reminder.models import Reminder
from reminder.forms import ReminderForm
from twilio.rest import Client
from django.conf import settings


class ReminderListView( ListView):
    model = Reminder
    template_name = "reminder_list.html"

    def get_queryset(self):
        return Reminder.objects.filter(user=self.request.user)


class ReminderCreateView( CreateView):
    model = Reminder
    form_class = ReminderForm
    template_name = "reminder_create.html"
    success_url = reverse_lazy("reminder_list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class ReminderUpdateView( UpdateView):
    model = Reminder
    form_class = ReminderForm
    template_name = "reminder_update.html"
    success_url = reverse_lazy("reminder_list")

    def get_queryset(self):
        return Reminder.objects.filter(user=self.request.user)


class ReminderDeleteView( DeleteView):
    model = Reminder
    template_name = "reminders/reminder_confirm_delete.html"
    success_url = reverse_lazy("reminder_list")

    def get_queryset(self):
        return Reminder.objects.filter(user=self.request.user)


 
def send_whatsapp(to, message):
    client = Client(
        settings.TWILIO_ACCOUNT_SID,
        settings.TWILIO_AUTH_TOKEN
    )

    client.messages.create(
        from_='whatsapp:+14155238886',

        body=message,

        to='whatsapp:+917356583005'


    )



