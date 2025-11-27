from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, 'index.html')
def books(request):
    return render(request, 'books.html')

def students(request):
    return render(request, 'students.html')

def issued(request):
    return render(request, 'issued.html')

def contact(request):
    return render(request, 'contact.html')

def about(request):
    return render(request, 'about.html')