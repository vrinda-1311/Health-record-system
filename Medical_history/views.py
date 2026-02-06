from django.shortcuts import render

from django.views.generic import View,CreateView,UpdateView,ListView

from Medical_history.models import Allergydetails,MedicalCondition,Surgerydetails

from Medical_history.forms import MedicalForm,SurgeryForm,AllergyForm

from django.urls import reverse_lazy


# Create your views here.
class ConditionCreateView( CreateView):
    model = MedicalCondition

    form_class = MedicalForm

    template_name = "medical.html"

    success_url = reverse_lazy("login")

    def form_valid(self, form):

        condition = form.save(commit=False)

        condition.user = self.request.user

        condition.save()

        return super().form_valid(form)
    
class ConditionList(ListView):

    model = MedicalCondition

    template_name = 'condition_list.html'

    def get_queryset(self):

        return MedicalCondition.objects.filter(user = self.request.user)
    
class ConditionUpdate(UpdateView):

    model = MedicalCondition

    form_class = MedicalForm

    template_name = 'condition_update.html'

    success_url = reverse_lazy('login')

    def get_queryset(self):

        return MedicalCondition.objects.filter(user = self.request.user)

    
class AllergyCreateView(CreateView):

    model = Allergydetails

    form_class = AllergyForm

    template_name = "allergy.html"

    success_url = reverse_lazy("login")

    def form_valid(self, form):

        allergy = form.save(commit=False)

        allergy.user = self.request.user

        allergy.save()

        return super().form_valid(form)

class Allergylist(ListView):

    model = Allergydetails

    template_name = "allergy_list.html"

    def get_queryset(self):

        return Allergydetails.objects.filter(user = self.request.user)
    
   
class AllergyUpdate(UpdateView):

    model = Allergydetails

    form_class = AllergyForm

    template_name = 'allergyupdate.html'

    success_url = reverse_lazy('login')

    def get_queryset(self):

        return Allergydetails.objects.filter(user = self.request.user)
    

    
class SurgeryCreateView(CreateView):

    model = Surgerydetails

    form_class = SurgeryForm

    template_name = "surgery.html"

    success_url = reverse_lazy("login")

    def form_valid(self, form):

        allergy = form.save(commit=False)

        allergy.user = self.request.user

        allergy.save()

        return super().form_valid(form)

class Surgerylist(ListView):

    model = Surgerydetails

    template_name = "surgery_list.html"

    def get_queryset(self):

        return Surgerydetails.objects.filter(user = self.request.user)
    
   
class SurgeryUpdate(UpdateView):

    model = Surgerydetails

    form_class = SurgeryForm

    template_name = 'surgery_update.html'

    success_url = reverse_lazy('login')

    def get_queryset(self):

        return Surgerydetails.objects.filter(user = self.request.user)