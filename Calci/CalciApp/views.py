from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')

def result(request):
    print(request)
    n1 = int(request.POST['Num 1'])
    n2= int(request.POST['Num 2'])
    print("n1:",n1)
    print("n2:",n2)

    if 'add' in request.POST:
        res = n1 + n2
    elif 'sub' in request.POST:
        res = n1 - n2
    elif 'mul' in request.POST:
        res = n1 * n2
    elif 'div' in request.POST:
        res = n1 / n2
    elif 'mod' in request.POST:
        res = n1 % n2
    elif 'expo' in request.POST:
        res = n1**n2
    return render(request,'result.html',{'res':res})