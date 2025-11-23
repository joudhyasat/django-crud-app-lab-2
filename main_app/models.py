from django.db import models
from django.urls import reverse

# Create your models here.
 
class Plant(models.Model):
 name=models.CharField(max_length=100)
 species=models.CharField(max_length=100)
 description=models.TextField(max_length=250)
 acqired_date=models.DateField('Date Acquired')
 water_frequency=models.IntegerField()
 location=models.CharField(max_length=100)


 def __str__(self):
  return self.name
 
 def get_absolute_url(self):
     return reverse("plant_detail", kwargs={"plant_id": self.id})
 
class Watering(models.Model):
   date=models.DateField("Watering Date")
   AMOUNT_CHOICES=[('L','Light'),('M','Medium'),('H','Heavy')]
   amount=models.CharField(
     max_length=1,
     choices=AMOUNT_CHOICES,
     default='M'
     )
   plant=models.ForeignKey(Plant,on_delete=models.CASCADE)

   def __str__(self):
     return f'{self.get_amount_display()} on {self.date}'





 

