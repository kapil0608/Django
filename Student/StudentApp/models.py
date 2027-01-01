from django.db import models

# Create your models here.

class College(models.Model):
    clg_name = models.CharField(max_length=100)
    Principal = models.CharField(max_length=100)
    est_year = models.IntegerField()
    address = models.CharField(max_length=100)

    def __str__(self):
        return self.clg_name

GRADES = [
    ('A+','a+'),
    ('A','a'),
    ('B','b'),
    ('C','c'),
    ('D','d'),
    ('E','e'),

]

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    address = models.CharField(max_length=100)
    marks = models.IntegerField()
    grade = models.CharField(max_length=100, choices=GRADES)

    clg = models.ForeignKey(College,related_name='colleges',on_delete=models.CASCADE)

    def __str__(self):
        return self.name