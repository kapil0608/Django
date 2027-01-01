from django.shortcuts import render

# Create your views here.

def first(request):
    context = {
        'name': 'Kapil Sharma',

        'cities' : ['Dabra','Gwalior','Agra',"Mathura","New Delhi"],

        'student_details':(
            {'name':'Kapil','degree':'BE','stream':'CS','marks':78,'address':'Bangalore',
             'skills':['C',"Python",'SQL','DSA'],'YOP':2024,'grade':'A'},

            {'name':'Ajay','degree':'BTech','stream':'EX','marks':85,'address':"Bhopal",
             'skills':['C','C+','C#','.Net','React'],'YOP':2022,'grade':'A'},

            {'name':'Aman','degree':'MCA','stream':'CSE','marks':65,'address':"Gwalior",
             'skills':['Java','CSS','SQL','React'],'YOP':2025,'grade':'B'},

            {'name':'vijay','degree':'BCA','stream':'CA','marks':35,'address':"Agra",
             'skills':['C','C++','','SQL','Python'],'YOP':2012,'grade':'F'},
             
            {'name':'Ajay','degree':'BTech','stream':'EX','marks':85,'address':"Bhopal",
             'skills':['SQL','C'
            'CC','PHP','.Net','Go'],'YOP':2021,'grade':'C'},
        )
    }
    return render(request,'index.html',context)

def second(request):
    return render(request,'second.html')
