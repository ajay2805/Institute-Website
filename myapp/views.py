from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .forms import *
from .models import *
from django.core.mail import send_mail
from django.core.mail.message import EmailMessage,BadHeaderError
from django.contrib.auth.models import User
from django.contrib.auth import login,logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.messages import success,warning
import random
from django.conf import settings
from django.contrib.auth.hashers import make_password
from django.contrib.auth.decorators import login_required
from . import request
import datetime

# Create your views here.
#homepagex
@login_required(login_url='signin')
def home(request):
    form=Queries()
    return render(request,'index.html',{'obj':form})

#coursepage
def course(request):
    return render(request,'courses.html')
#logout
def signout(request):
    logout(request)
    return redirect('signin')
  
#forgetpassword page
def send_and_verify_otp(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
          user_register = Userregister.objects.get(Email=email)
          user = user_register.userid 
        except Userregister.DoesNotExist:
           messages.error(request, 'User with the specified email does not exist.')
           return redirect('forget') 

        if user is None:
            messages.error(request, 'User with the specified email does not exist.')
            return redirect('forget')  

        otp = ''.join([str(random.randint(0, 9)) for _ in range(6)])

        otp_verification = OTPVerification.objects.create(user=user, otp=otp)
        try:
            subject = 'Your OTP for Login'
            message = f'Your OTP is: {otp}'
            from_email = settings.EMAIL_HOST_USER
            recipient_list = [email]                                                                                
            send_mail(subject, message, from_email, recipient_list)
            return redirect('new_password', otp_verification_id=otp_verification.id)
        except Exception as e:
            print(f'Email sending failed: {e}')
            messages.error(request, 'Error sending OTP. Please try again.')
            return redirect('forget')  
    return render(request, 'forget.html')
def new_password(request, otp_verification_id):
    otp_verification = get_object_or_404(OTPVerification, id=otp_verification_id)
    if request.method == 'POST':
        entered_otp = request.POST.get('otp')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        if entered_otp == otp_verification.otp:
            if new_password == confirm_password:
                user = otp_verification.user
                user.password = make_password(new_password)
                user.save()
                otp_verification.delete()
                messages.success(request, 'Password changed successfully. You can now log in.')
                return redirect('signin') 
            else:
                messages.error(request, 'New password and confirm password do not match.')
        else:
            messages.error(request, 'Invalid OTP. Please try again.')

    return render(request, 'new_password.html', {'otp_verification_id': otp_verification_id})
#about page
@login_required(login_url='signin')
def about(request):
    return render(request,'about.html')
#register page
def register(request):
    if request.method=="POST":
            user_First_name=request.POST['First_name']
            user_Last_name=request.POST['Last_name']
            user_Gender=request.POST['Gender']
            user_Date_of_birth=request.POST['Date_of_birth']
            user_Email=request.POST['Email']
            user_Phone_number=request.POST['Phone_number']
            user_Country=request.POST['Country']
            user_State=request.POST['State']
            user_Cities=request.POST['City']
            user_Hobbies=request.POST['Hobbies']
            user_course=request.POST['Course']
            user_Image=request.FILES['Image']
            username=request.POST['username']
            password=request.POST['password']
            if User.objects.filter(username=username).exists() :
                messages.warning(request,"Username Already Exist")
                form=UserregisterForm(request.POST,request.FILES)
                return render(request,'register.html',{'form':form})   
            if Userregister.objects.filter(Email=user_Email).exists():
              messages.warning(request,"Email Already Exist")
              form=UserregisterForm(request.POST,request.FILES)
              return render(request,'register.html',{'form':form})
            if not user_First_name.isalpha():
                messages.warning(request,' Only alphabets are allowed for the First Name.')
                form=UserregisterForm(request.POST,request.FILES)
                return render(request,'register.html',{'form':form})
            if not user_Last_name.isalpha():
               messages.warning(request,' Only alphabets are allowed for the Last Name.')
               form=UserregisterForm(request.POST,request.FILES)
               return render(request,'register.html',{'form':form})
            try:
               int(user_Phone_number) 
            except ValueError:
               messages.warning(request,'Please enter a valid phone number.')
               form=UserregisterForm(request.POST,request.FILES)
               return render(request,'register.html',{'form':form})
            if not user_Country.isalpha():
               messages.warning(request,' Only alphabets are allowed for the Country.')
               form=UserregisterForm(request.POST,request.FILES)
               return render(request,'register.html',{'form':form})
            if not user_State.isalpha():
               messages.warning(request,' Only alphabets are allowed for the State.')
               form=UserregisterForm(request.POST,request.FILES)
               return render(request,'register.html',{'form':form})
            if not user_Cities.isalpha():
               messages.warning(request,' Only alphabets are allowed for the City.')
               form=UserregisterForm(request.POST,request.FILES)
               return render(request,'register.html',{'form':form})
            if not user_course.isalpha():
               messages.warning(request,' Only alphabets are allowed for the Course.')
               form=UserregisterForm(request.POST,request.FILES)
               return render(request,'register.html',{'form':form})
            newuser=User(username=username)
            newuser.set_password(password)
            newuser.save()
        # User.objects.create
            user=User.objects.get(username=username)
            Userregister.objects.create(userid=user,First_name=user_First_name,Last_name=user_Last_name,Gender=user_Gender,Date_of_birth=user_Date_of_birth,Email=user_Email
                                    ,Phone_number=user_Phone_number,Country=user_Country,State=user_State,City=user_Cities,
                                    Course=user_course,Hobbies=user_Hobbies,Image=user_Image).save()
            return redirect('signin')
    form=UserregisterForm
    return render(request,'register.html',{'form':form})
#contact page
@login_required(login_url='signin')
def clearense(request):   
    if request.method=="POST":
        user_name=request.POST['Name']
        user_subject=request.POST['Subject']
        user_phonenumber=request.POST['Mobile_number']
        user_message=request.POST['Message']
        tomail='ajajay2805@gmail.com'
        frommail=request.POST['Email']
        if not user_name.isalpha():
               messages.warning(request,' Only alphabets are allowed for the Name.')
               form=Queries(request.POST,request.FILES)
               return render(request,'contact.html',{'obj':form})
        try:
               int(user_phonenumber) 
        except ValueError:
               messages.warning(request,'Please enter a valid phone number.')
               form=Queries(request.POST,request.FILES)
               return render(request,'contact.html',{'obj':form})
        try:
            email = EmailMessage(
                user_subject,
                f'Name: {user_name}\nSubject: {user_subject}\nPhone Number: {user_phonenumber}\nMessage: {user_message}',
                frommail,
                [tomail],
                reply_to=[frommail],
            )
            email.send()
            messages.success(request, 'Mail sent successfully')
        except BadHeaderError:
            messages.warning(request, 'Invalid header found in the email. Please try again.')
        except Exception as e:
            messages.warning(request, f'Error sending email check your internet')
    form=Queries
    return render(request,'contact.html',{'obj':form})  
# login page
def signin(request):
    if request.method=='POST':
        user_name=request.POST['UserName']
        user_password=request.POST['Password']   
        if User.objects.filter(username=user_name).exists():
            is_user=User.objects.get(username=user_name)
            if is_user.check_password(user_password):
                login(request,is_user)
                if is_user.is_superuser==True:
                    return redirect('dashboard')
                return redirect('index')
            else:
                form=User_page()
                messages.warning(request,'Password Incorrect')
                return render(request,'login.html',{'value':form})
        else:
            form=User_page()
            messages.warning(request,'User Not Exist')
            
            return render(request,'login.html',{'value':form})
    else:   
        form=User_page()
        return render(request,'login.html',{'value':form})
    #dashboardpage
@login_required(login_url='signin')
def dashboard(request):
      return render(request,'dashboard.html')
def studentlist(request):
      details=Userregister.objects.all()
      return render(request,'studentlist.html',{'details':details})
def delete(request,id):
    my_model_instance=get_object_or_404(Userregister,pk=id)
    my_model_instance.delete()
    return redirect('studentlist')
def edit(request,id):
    if request.method=='POST':
      my_model_instance=get_object_or_404(Userregister,pk=id)
      print(my_model_instance)
      form=UserForm(request.POST,request.FILES,instance=my_model_instance)
      if form.is_valid():
          form.save()
          return redirect('studentlist') 
      else:
          
          return HttpResponse(form.errors)
    else:
        details=Userregister.objects.get(id=id)
        form=UserForm(instance=details)
        return render(request,'update.html',{'form':form})  
def update(request):
    form=UserForm()
    return render(request,'update.html',{'form':form})
    