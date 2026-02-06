from django.shortcuts import render,redirect

from django.views.generic import View

from user_app.models import CustomUser

from user_app.forms import Userregisterform,Forgotemailform,ResetPasswordform,OtpVerifyform

from django.contrib.auth import authenticate,login,logout

from django.core.mail import send_mail

from django.contrib.auth.hashers import make_password

import random



# Create your views here.

class Registeration(View):

    def get (self,request):

        form = Userregisterform

        return render (request,"signup.html",{"form":form})
    
    
    def post(self,request):
    
      print(request.POST)
    
      form = Userregisterform(request.POST)
      
      if form.is_valid():
    
          print(form.cleaned_data)
          CustomUser.objects.create_user(username = form.cleaned_data.get("username"),
                                         email = form.cleaned_data.get("email"),
                                         mobile_number = form.cleaned_data.get("mobile_number"),
                                         password = form.cleaned_data.get("password"))
    
          return redirect("home")
      return render(request,"signup.html")  
    
class Login(View):

    def get(self,request):

        return render(request,"signin.html")
    
    def post(self,request):

        username = request.POST.get("username")

        password = request.POST.get("password")

        user = authenticate(request,username= username,password= password)

        if user:

            login(request,user)

            return redirect ("home")
        
        return render(request,"signin.html")


class Logout(View):

    def get(self,request):

        logout(request)

        return redirect("login")
    

class ForgotPasswordView(View):

    def get(self,request):

        form = Forgotemailform()

        return render(request,"forgot.html",{"form":form})
    
    def post(self,request):

        email = request.POST.get('email')

        user = CustomUser.objects.get(email = email)

        if user:

            otp_generate = random.randint(1000,9999)

            request.session['otp'] = otp_generate

            request.session['email'] = email

            send_mail(subject = "Forgot password",
                      message = str(otp_generate),
                      from_email = "vrindaunni13@gmail.com",
                      recipient_list = [email])

            print("done")

        return render(request,"forgot.html")    
    

class OtpVerifyView(View):

    def get(self,request):

        form = OtpVerifyform()

        return render(request,"verifiy.html",{"form":form})
    
    def post(self,request):

        form = OtpVerifyform(request.POST)

        otp = request.POST.get("otp") 

        if request.session.get("otp") == int(otp):

            return redirect("reset")
        
        form = OtpVerifyform()

        return render(request,"verifiy.html",{"form":form})


class ResetPasswordView(View):

    def get(self,request):

        form = ResetPasswordform()

        return render(request,"reset.html",{"form":form})

    def post(self,request):

        new_password = request.POST.get("new_password")

        confirm_password = request.POST.get("confirm_password")

        if new_password != confirm_password:

            return render(request,"reset.html")
        
        email = request.session.get("email")

        user = CustomUser.objects.get(email = email)

        user.password = make_password(new_password)

        user.save()

        return redirect("login")
    
class BaseView(View):

    def get(self,request):

        return render(request,"base.html")

class Homeview(View):

    def get(self,request):

        return render(request,"home.html")
    

