from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.forms import UserCreationForm  #Usercreation form signup er kaj kore thake
from django.contrib.auth.forms import AuthenticationForm  #Authentication form login er kaj kore thake
from resources.forms import Usercf
from django.views import View
from django.views.generic.base import TemplateView

   
# Create your views here.
def Math(request):
    return HttpResponse("Welcome to the Math Course!")
def Physics(request):
    return HttpResponse("Welcome to the Physics Course!")
def Chemistry(request):
    return render(request, 'resources/freeresources.html', {'chem': 2})
def Biology(request):
   return render(request, 'resources/blog.html',{'fcrs':5, 'Anik':"Future Big Thing"})
def Big_Data(request):
    Available_Courses = {'fcourses': ["Math", "Physics", "Chemistry", "Biology"]}
    return render(request, 'resources/Big_Data.html',  Available_Courses)


def User_Signup(request):
    if request.method == 'POST':
        frm= Usercf(request.POST)
        if frm.is_valid():
            frm.save()
            
    else:
        frm= Usercf()
    return render(request, 'resources/signup.html', {'form': frm})

def User_Login(request):
    frm= AuthenticationForm()
    return render(request, 'resources/login.html', {'form': frm})

class FirstView(View):
    def get(self, request):
        return render(request, 'resources/','blog.html', {'fcrs':5, 'Anik':"Future Big Thing"})

class First_templateView(TemplateView):
    template_name = 'resources/Big_Data.html'
       
    
