"""
URL configuration for library project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from home import views as hviews
from user import views as uviews

urlpatterns = [
    path('admin/', admin.site.urls),

    #home app urls
    path('', hviews.hhome , name='hhome'),
    path('login/', hviews.hlogin , name='hlogin'),
    path('signup/', hviews.hsignup , name='hsignup'),
    #user app urls
    path('home/', uviews.index, name='index'),
    path('books/', uviews.books, name='books'),
    path('students/', uviews.students, name='students'),
    path('issued/', uviews.issued, name='issued'),
    path('contact/', uviews.contact, name='contact'),
    path('about/', uviews.about, name='about'),



    
]
