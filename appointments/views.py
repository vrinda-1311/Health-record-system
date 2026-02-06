from django.shortcuts import render,redirect

from django.views.generic import View,ListView,CreateView,UpdateView,DeleteView

from appointments.models import AppointmentModel,Payment

from appointments.forms import Apponitmentform

from django.urls import reverse_lazy

import razorpay

from django.conf import settings

# Create your views here.

class AppointmentCreate(CreateView):

    model = AppointmentModel

    form_class = Apponitmentform

    template_name = "appointment_create.html"

    success_url = reverse_lazy('signup')

    def form_valid(self, form):

        form.instance.patient = self.request.user

        return super().form_valid(form)
class AppointmentList(ListView):
    model = AppointmentModel

    template_name = 'appointment_list.html'

    def get_queryset(self):
        
        return AppointmentModel.objects.filter(patient=self.request.user)

    
class AppointmentUpdate(UpdateView):

    model = AppointmentModel

    form_class = Apponitmentform

    template_name = "appointment_update.html"

    success_url = reverse_lazy('signup')

    def get_queryset(self):
        return AppointmentModel.objects.filter(patient = self.request.user)

class AppointmentDelete(DeleteView):

    model = AppointmentModel

    template_name = 'appointment_delete.html'

    success_url = reverse_lazy('signup')

    
class CreatePaymentview(View):

    template_name = "premium_payment.html"

    def get(self,request):

        amount = 10000 

        Client = razorpay.Client(auth=(settings.RAZOR_KEY_ID,settings.RAZOR_KEY_SECRET ))

        razorpay_order = Client.order.create({'amount':amount,
                                              'currency':'INR'})
        
        order_id = razorpay_order['id']

        order = Payment.objects.create(user = request.user,
                                            order_id = order_id,
                                            amount = amount)
        
        return render(request,'payment.html',{"order":order,
                                              "amount":amount,
                                              "key_id":settings.RAZOR_KEY_ID})
    
class PaymentSuccessView(View):

    def post(self,request):

        payment_id = request.POST.get("razorpay_payment_id")

        order_id = request.POST.get("razorpay_order_id")

        signature = request.POST.get("razorpay_signature")

        order = Payment.objects.get(order_id =order_id )

        order.payment_id = payment_id

        order.signature = signature

        order.is_paid = True

        order.save()

        return redirect('home')


