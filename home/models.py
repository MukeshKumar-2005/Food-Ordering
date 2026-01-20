from django.db import models

from django.dispatch import receiver

class Student(models.Model):
    #id = models.AutoField()
    name = models.CharField(max_length=100,default="none")
    age = models.IntegerField(default=10)
    email = models.EmailField(default="none")
    address = models.TextField(default="none")
    phone = models.IntegerField(default=0)
    


class Product(models.Model):
    pass


class Car(models.Model):
    car_name = models.CharField(max_length=100)
    speed = models.IntegerField(default=60)
     
    def __str__(self):
        return self.car_name
    