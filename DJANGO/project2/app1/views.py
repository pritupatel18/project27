from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,"home.html")

def index(request):
    return render(request,"index.html")

def courses(request):
    return render(request,"courses.html")

def about(request):
    # cname = "python"
    # duration = "2 months"
    # fees = "5000"
    # result = 45
    # data = {'nm':cname,'du':duration,'fe':fees,'re':result}
    cname = ['python','java','php','c']
    fees = [5000,7000,3000,4500]
    # data= {'nm':cname,'fe':fees}
    # return render(request,"about.html",data)
    
    details = {
        'cname':cname,
        'fees':fees
    }
    return render(request,"about.html",{'data':details})


def contact(request):
    return render(request,"contact.html")

