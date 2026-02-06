from django.db import models

from user_app.models import CustomUser

# Create your models here.

class MedicalCondition(models.Model):

    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE)

    condition_name = models.CharField(max_length=100)

    diagonsed_date = models.DateField(null=False,blank=True)

    status = models.CharField(max_length=100,
                              choices=[("active","active"),
                                       ("resolved","resolved"),
                                       ("chronic","chronic"),
                                       ]
                                       )
    
class Allergydetails(models.Model):
        
        user = models.ForeignKey(CustomUser,on_delete=models.CASCADE)

        allergy_type = models.CharField(max_length=100)

        reaction = models.CharField(max_length=100)

        severity = models.CharField(max_length=50,
                                    choices=[('mild','mild'),
                                             ('moderate','moderate'),
                                             ('severe','severe')])
class Surgerydetails(models.Model):
      
         user = models.ForeignKey(CustomUser,on_delete=models.CASCADE)

         surgery_name = models.CharField(max_length=100)

         surgery_date = models.DateField()

         hospital_name = models.CharField(max_length=100)

         surogen_name = models.CharField(max_length=50)

      
      




    

