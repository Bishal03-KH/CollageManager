from django.db import models

# Create your models here.


    
class Course(models.Model):
    name =   models.CharField(max_length=500)
    credit_hour = models.IntegerField()
    descriptiom = models.CharField(max_length=5000)
    
    def __str__(self):
        return self.name
    
class Collage(models.Model):
    name = models.CharField(max_length=500)
    address = models.CharField(max_length=255,blank =True)
    course = models.ForeignKey('Course', on_delete=models.CASCADE)  
    image = models.ImageField(upload_to='photos/',blank=True)
    email = models.EmailField( max_length=254)
    phone =models.IntegerField()
    
    
    def __str__(self):
        return self.name    
    
    
    
    
    