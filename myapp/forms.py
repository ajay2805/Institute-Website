from typing import Any
from django import forms
from django.core.exceptions import ValidationError
from .models import *
class UserregisterForm(forms.ModelForm):
    username=forms.CharField(widget=forms.TextInput(attrs={'style':'width:210px;'}))
    password=forms.CharField(widget=forms.PasswordInput(attrs={'style':'width:210px;'}))
    class Meta:
        model = Userregister
        # fields = '__all__'
        exclude=['userid']
        widgets={   'Date_of_birth':forms.DateInput(attrs={'style':'width:210px;','class': 'datepicker form-control'}),
                    'Gender':forms.Select(attrs={'style':'width:220px;','class':'form-control'}),
                    'Email':forms.EmailInput(attrs={'style':'width:210px;','class':'form-control'}),
                    'Phone_number':forms.TextInput(attrs={'style':'width:210px;','class':'form-control'}),
                    'Course':forms.TextInput(attrs={'style':'width:210px;','class':'form-control'}),
                    'Country':forms.TextInput(attrs={'style':'width:210px','class':'form-control'}),
                    'State':forms.TextInput(attrs={'style':'width:210px;','class':'form-control'}),
                    'City':forms.TextInput(attrs={'style':'width:210px;','class':'form-control'}),
                    'Hobbies':forms.Select(attrs={'style':'width:220px;','class':'form-control'}),
                    'Image':forms.FileInput(attrs={'style':'width:210px;','class':'form-control'}),
                    'First_name':forms.TextInput(attrs={'style':'width:210px;','class':'form-control'}),
                    'Last_name':forms.TextInput(attrs={'style':'width:210px;','class':'form-control'}),
                 }  
     
class Queries(forms.Form):
    Name=forms.CharField()    
    Email=forms.EmailField()
    Mobile_number=forms.CharField(max_length=12)
    Subject=forms.CharField(max_length=50)
    Message=forms.CharField(widget=forms.TextInput(attrs={'style':"height:50px;"}))
    
    
class User_page(forms.Form) :
    UserName=forms.CharField( max_length=50)   
    Password=forms.CharField(widget=forms.PasswordInput)                                                                            
class Forget(forms.Form):
  EnterYourEmail=forms.EmailField()
  
class UserForm(forms.ModelForm):
    class Meta:
        model = Userregister
        # fields = '__all__'
        exclude=['userid']
        widgets={   'Date_of_birth':forms.DateInput(attrs={'style':'width:210px;','class': 'datepicker'}),
                    'Gender':forms.Select(attrs={'style':'width:210px;'}),
                    'Email':forms.TextInput(attrs={'style':'width:210px;'}),
                    'Phone_number':forms.TextInput(attrs={'style':'width:210px;'}),
                    'Course':forms.TextInput(attrs={'style':'width:210px;'}),
                    'Country':forms.TextInput(attrs={'style':'width:210px'}),
                    'State':forms.TextInput(attrs={'style':'width:210px;'}),
                    'Cities':forms.TextInput(attrs={'style':'width:210px;'}),
                    'Hobbies':forms.TextInput(attrs={'style':'width:210px;'}),
                    'Image':forms.FileInput(attrs={'style':'width:210px;'}),
                    'First_name':forms.TextInput(attrs={'style':'width:210px;'}),
                    'Last_name':forms.TextInput(attrs={'style':'width:210px;'}),
                 
                 }        
        