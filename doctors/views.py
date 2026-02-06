from django.shortcuts import render

from django.views.generic import View,ListView,CreateView,UpdateView,DeleteView

from doctors.models import DoctorProfile

from doctors.forms import DoctorForm

from django.urls import reverse_lazy

# Create your views here.

class DoctorCreate(CreateView):

    model =DoctorProfile

    form_class = DoctorForm

    template_name = "doctor_add.html"

    success_url = reverse_lazy('signup')

    def form_valid(self, form):
        doctors = form.save(commit=False)
        doctors.user = self.request.user
        doctors.save()
        return super().form_valid(form)
class DoctortList(ListView):

    model = DoctorProfile

    template_name= 'doctor_list.html'

    def get_queryset(self):

        return DoctorProfile.objects.filter(user = self.request.user)
    
class DoctorUpdate(UpdateView):

    model = DoctorProfile

    form_class = DoctorForm

    template_name = "doctor_update.html"

    success_url = reverse_lazy('signup')

    def get_queryset(self):
        return DoctorProfile.objects.filter(patient = self.request.user)

class DoctorDelete(DeleteView):

    model = DoctorProfile

    template_name = 'docotr_delete.html'

    success_url = reverse_lazy('signup')