from django.db import models

# Create your models here.

class Cars(models.Model):
    nomi= models.CharField(max_length=100)
    color = models.CharField(max_length=100)
    narxi= models.IntegerField()


class Books(models.Model):
    Nomi= models.CharField(max_length=100)
    muallifi= models.CharField(max_length=100)
    narxi=models.CharField(max_length=100)
    pages= models.IntegerField()

class Person(models.Model):
    Ism_familya= models.CharField(max_length=100)
    Ochestva= models.CharField(max_length=100)
    yoshi= models.IntegerField()

class Films(models.Model):
    nomi = models.CharField(max_length=100)
    muallifi = models.CharField(max_length=100)
    since_year = models.IntegerField
    prosmotr= models.IntegerField()

class Fruits(models.Model):
    Nomi= models.CharField(max_length=100)
    rangi= models.CharField(max_length=100)
    foydasi= models.CharField(max_length=100)
    sanasi= models.IntegerField()