from django.shortcuts import render

def home(request):
    return render(request, 'index.html')
def loginpage(request):
    return render(request, 'login.html')
def buying(request):
    return render(request, 'buy.html')
def service(request):
    return render(request, 'srevices.html')

def land(request):
    return render(request, 'land.html')

