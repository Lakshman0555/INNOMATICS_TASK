from django.db import models

# Create your models here.
class Data(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=40)
    category = models.CharField(max_length=30)
    image=models.ImageField()
    price=models.IntegerField()
    promoted = models.BooleanField(default=True)
    description = models.CharField(max_length=100)