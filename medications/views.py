from django.shortcuts import render

from django.urls import reverse_lazy

from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from medications.models import Medications

from medications.forms import MedicationForm
# Create your views here.

class MedicationCreateView( CreateView):

    model = Medications

    form_class = MedicationForm

    template_name = "medication_create.html"

    success_url = reverse_lazy("medication_list")

    def form_valid(self, form):

        form.instance.user = self.request.user

        return super().form_valid(form)
    
class MedicationListView( ListView):

    model = Medications

    template_name = "medication_list.html"

    def get_queryset(self):

        return Medications.objects.filter(user=self.request.user)
    
class MedicationUpdateView( UpdateView):

    model = Medications

    form_class = MedicationForm

    template_name = "medication_update.html"

    success_url = reverse_lazy("medication_list")

    def get_queryset(self):

        return Medications.objects.filter(user=self.request.user)
    
class MedicationDeleteView(DeleteView):

    model = Medications

    template_name = "medication_delete.html"

    success_url = reverse_lazy("medication_list")

    def get_queryset(self):

        return Medications.objects.filter(user=self.request.user)


