from django.db import models


class Group(models.Model):
    name = models.CharField(max_length=100)
    start_date = models.DateField()



class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    joined_at = models.DateTimeField(auto_now_add=True)
    groups = models.ManyToManyField(Group, blank=True)



