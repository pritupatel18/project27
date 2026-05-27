from django.shortcuts import render

# Create your views here.

def java(request):
    return render(request,"java.html")

def python(request):
    return render(request,"python.html")

def courses(request):
    return render(request,"courses.html")

def home(request):
    return render(request,"home.html")

def contact(request):
    return render(request,"contact.html")

def about(request):
    return render(request,"about.html")