from django.db import models

# Create your models here.
class Book(models.Model):
    sl_no = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    catagory = models.CharField(max_length=100)
    availability = models.BooleanField(default=False)

    def __str__(self):
        return self.title
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    enrollment_number = models.CharField(max_length=20, unique=True)
    password = models.CharField(max_length=100)
    

    def __str__(self):
        return self.name