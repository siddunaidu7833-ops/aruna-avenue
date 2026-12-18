from django.shortcuts import render,redirect
from django.views import View
from .form import RegisterForm,LoginForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

# Create your views here.
class AccontVies(View):
    def get(self,request):
        emtyform=RegisterForm()
        return render(request,'accounts/register.html',{'form':emtyform})
    def post(self,request):
         detaform=RegisterForm(request.POST)
         if detaform.is_valid()==True:
             uname=detaform.cleaned_data['username']
             pwd=detaform.cleaned_data['password']
             email=detaform.cleaned_data['email']
             userobj=User.objects.create(username=uname,password=pwd,email=email)
             userobj.set_password(pwd)
             userobj.save()
             return redirect('loginurl')
         else:
             return render(request,'accounts/register.html',{'form':detaform})
class LoginView(View):
    def get(self,request):
        emtyform=LoginForm()
        return render(request,'accounts/login.html',{'form':emtyform})
    def post(self,request):
        detaform=LoginForm(request.POST)
        if detaform.is_valid()== True:
            uname=detaform.cleaned_data['username']
            pwd=detaform.cleaned_data['password']
            userobj=authenticate(username=uname,password=pwd)
            if userobj is None:
                return redirect('loginurl')
            else:
                login(request,user=userobj)
                return redirect('homeurl')
        else:
            return render(request,'accounts/login.html',{'form':detaform})
class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect('loginurl')