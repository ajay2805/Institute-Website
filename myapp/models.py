from django.db import models
from django.contrib.auth.models import User
# Create your models here.
# for registeration page
class Userregister(models.Model):
    userid=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    First_name=models.CharField(max_length=50)
    Last_name=models.CharField(max_length=50)
    gender_choices=[('Male','Male'),('Female','Female'),('Others','Others')]
    Gender=models.CharField(max_length=10,choices=gender_choices)
    Date_of_birth=models.DateField(null=True)
    Email=models.EmailField(unique=True)
    Phone_number=models.IntegerField()
    Country=models.CharField( max_length=50)
    State=models.CharField( max_length=50)
    City=models.CharField(max_length=50,null=True)
    Course=models.CharField( max_length=50,null=True)
    Hobby_Choices = [
        ('reading', 'Reading'),
        ('sports', 'Sports'),
        ('music', 'Music'),
        ('gaming', 'Gaming'),
        ('traveling', 'Traveling'),]
    Hobbies=models.CharField(max_length=100,blank=True,choices=Hobby_Choices)
    Image=models.FileField(upload_to='profile')
    def __str__(self):
        return self.First_name
    
#for otp saving
class OTPVerification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    otp = models.CharField(max_length=6)

