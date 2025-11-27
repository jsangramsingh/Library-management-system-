from django.shortcuts import render

# Create your views here.
def hhome(request):
    return render(request, 'home.html')

def hlogin(request):
    return render(request, 'login.html')

def hsignup(request):
    return render(request, 'signup.html')


