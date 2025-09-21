from django.db import models

# Create your models here.


class Student(models.Model):
    name = models.CharField(max_length=100)
    dept = models.CharField(max_length=100)
    gpa = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    dept = models.CharField(max_length=100)
    joining_date = models.DateField()
    contact = models.CharField(max_length=100)


class Employee(models.Model):
    name = models.CharField(max_length=100)
    salary = models.CharField(max_length=100)
    joining_date = models.DateField()
    contact = models.CharField(max_length=100)


class Course(models.Model):
    name = models.CharField(max_length=200)   
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    duration_weeks = models.IntegerField()


class Exam(models.Model):
    name = models.CharField(max_length=100)   
    subject = models.CharField(max_length=100)
    max_marks = models.IntegerField()
    date = models.DateField()
