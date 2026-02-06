"""
URL configuration for health_record project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from user_app.views import *
from Medical_history.views import *
from labresult.views import *
from appointments.views import *
from doctors.views import *
from django.conf.urls.static import static
from django.conf import settings
from reminder.views import *
from medications.views import *


urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup/',Registeration.as_view(),name="signup"),
    path('signin/',Login.as_view(),name="login"),
    path('logout/',Logout.as_view(),name="logout"),
    path('forgot/',ForgotPasswordView.as_view(),name="forgot"),
    path('verifiy/',OtpVerifyView.as_view(),name="verifiy"),
    path('reset/',ResetPasswordView.as_view(),name="reset"),
    path('',BaseView.as_view(),name="base"),

    path('condtioncreate/',ConditionCreateView.as_view(),name="condition_add"),
    path('conditionlist/',ConditionList.as_view(),name="conditionlist"),

    path('allergycreate/',AllergyCreateView.as_view(),name="allergy_add"),
    path('allergylist/',Allergylist.as_view(),name="view_allergy"),
    path('allergyupdate/<int:pk>',AllergyUpdate.as_view(),name="update_allergy"),

    path('surgerycreate/',SurgeryCreateView.as_view(),name="surgery_add"),
    path('surgerylist/',Surgerylist.as_view(),name="surgery_list"),
    path('surgeryupdate/<int:pk>',SurgeryUpdate.as_view(),name="surgery_update"),

    path('labcreate/',LabresultCreate.as_view(),name="labcreate"),
    path('labupdate/<int:pk>',LabresultUpdate.as_view(),name="labupdate"),
    path('lablist/',LabresultList.as_view(),name="lablist"),

    path('doctor/',DoctorCreate.as_view(),name="doctor_add"),
    path('doctorlist/',DoctortList.as_view(),name = "doctor_list"),
    path('docorsupdate/',DoctorUpdate.as_view(),name="doctor_update"),
    path('doctordelete/',DoctorDelete.as_view(),name="doctor_delete"),

    path('appocreate/',AppointmentCreate.as_view(),name="appointment_add"),
    path('appolist/',AppointmentList.as_view(),name="appointment_list"),
    path('appoupdate/',AppointmentUpdate.as_view(),name="appointment_update"),
    path('appodelete/',AppointmentDelete.as_view()),

    path('reminderadd/',ReminderCreateView.as_view(),name="reminder_add"),
    path('reminderlist/',ReminderListView.as_view(),name="reminder_list"),
    path('reminderupdate/<int:pk>',ReminderUpdateView.as_view(),name="reminder_update"),

    path('medicationadd/',MedicationCreateView.as_view(),name="medication_add"),
    path('medicationlist/',MedicationListView.as_view(),name="medication_list"),
    path('medicationupdate/',MedicationUpdateView.as_view(),name="medication_update"),

    path('home/',Homeview.as_view(),name="home")
    

]+ static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)