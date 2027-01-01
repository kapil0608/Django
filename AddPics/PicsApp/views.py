from django.shortcuts import render

# Create your views here.

def home(request):
    context={'name':'EAGLE IMAGE'}
    return render(request,'home.html',context)

def result(request):
    return render(request,'result.html')