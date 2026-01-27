
from django.shortcuts import render, HttpResponse,redirect
from django.contrib.auth import authenticate,login, logout
from django.contrib.auth.models import User


# Create your views here.

def signin(request):

    if request.method == "POST":
         uname = request.POST.get('username')
         pwd = request.POST.get('password')

         user = authenticate(request=request, username = uname, password = pwd)
         
         if user is not None:
             login(request, user)
             return redirect('home')
         else:
             return HttpResponse("Username or password is incorrect!!")

    return render(request=request, template_name="signin.html")



def coverpage(request):
    return render(request=request, template_name="coverpage.html")

def homepage(request):

    return render(request=request, template_name="homepage.html")

def registration(request):
     
     if request.method == "POST":
         name = request.POST.get('username')
         email = request.POST.get('email')
         pwd = request.POST.get('password1')
         repwd = request.POST.get('password2')
         ph = request.POST.get('phonenumber')

        
         if pwd != repwd :
             return HttpResponse("Your password and confirm password is not same") 
         
         elif len(ph) != 10:
             return HttpResponse("Please enter the valid phone number")

         else:
             my_user = User.objects.create_user(name, email, pwd)
             my_user.save()

             return redirect("signin")
         




     return render(request=request, template_name="registration.html")

def logout(request):
    logout(request)
    return redirect('login')
