from django.db import models

# What is model??
# Model is a structure that defines the structure of the data that will be stored in the database. 

# Create your models here.

class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.IntegerField()

    def __str__(self):
        return f"{self.name} ({self.code})"

class Student(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()   
    age = models.IntegerField()
    phone = models.CharField(max_length=10, blank=True)

    def __str__(self):
        return self.name
