from django.shortcuts import render,redirect

from labresult.models import Labresult

from labresult.forms import LabresultForm

from django.views.generic import View,CreateView,ListView,UpdateView,DeleteView

from django.urls import reverse_lazy

# Create your views here.

class LabresultCreate(CreateView):

    model = Labresult

    form_class = LabresultForm

    template_name = "labresult_create.html"

    success_url = reverse_lazy('login')

    def form_valid(self, form):
        lab = form.save(commit=False)
        lab.user = self.request.user
        lab.save()
        return super().form_valid(form)
    
class LabresultUpdate(UpdateView):

    model = Labresult

    form_class = LabresultForm

    template_name = "labupdate.html"

    success_url = reverse_lazy('login')

    def get_queryset(self):
        return Labresult.objects.filter(user = self.request.user)
    
class LabresultList(ListView):

    model = Labresult

    template_name = "resultlist.html"

    def get_queryset(self):
        return Labresult.objects.filter(user = self.request.user)
    
class Labresultdelete(DeleteView):

    model = Labresult

    template_name = "reslutdelete.html"

    success_url = reverse_lazy('home')

    def get_queryset(self):
        return Labresult.objects.filter(user = self.request.user)
    