from django.shortcuts import render
from .home import home2

def home(request):
    return render(request,'home.html',{'message':home2})

def about(request):
    return render(request,'about.html')