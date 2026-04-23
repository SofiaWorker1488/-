from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=500)

class Tovar(models.Model):
    name = models.CharField(max_length=1000)
    cost = models.FloatField()
    amount = models.IntegerField()
    kat =  models.ForeignKey(Category, on_delete=models.RESTRICT)