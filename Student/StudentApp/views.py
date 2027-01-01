from django.shortcuts import render
from StudentApp.models import College

# Create your views here.

def home(request):
    allclgs = College.objects.all()
    print(allclgs)
    return render(request,'home.html',{'allclgs':allclgs})

def info(request,id=0):
    clg_info = College.objects.get(id=id)
    print(clg_info)
    context= {'clg_info':clg_info}
    return render(request,'info.html',context)