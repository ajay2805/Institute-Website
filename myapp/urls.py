from django.urls import path
from .views import *

urlpatterns =[
    path('',home,name='index'),
    path('about',about,name="about"),
    path('contact',clearense,name="contact"),
    path('register',register,name="register"),
    path('course',course,name="course"),
    path('login',signin,name="signin"),
    path('forget',send_and_verify_otp,name="forget"),
    path('new_password/<int:otp_verification_id>/',new_password, name='new_password'),
    path('dashboard',dashboard,name="dashboard"),
    path('logout',signout,name="logout"),
    path('list/',studentlist,name="studentlist"),
    path('delete/<int:id>/',delete,name='delete'),
    path('<int:id>/',edit,name='edit'),
    path('update',update,name="update"),
    
]   