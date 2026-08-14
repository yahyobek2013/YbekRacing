from django.db import models

class PlayerProfile(models.Model):
    nickname=models.CharField(max_length=80,unique=True)
    coins=models.PositiveIntegerField(default=1200)
    level=models.PositiveIntegerField(default=1)
    selected_car=models.PositiveIntegerField(default=0)
    def __str__(self): return self.nickname

class Vehicle(models.Model):
    name=models.CharField(max_length=80)
    emoji=models.CharField(max_length=8,default="🚗")
    price=models.PositiveIntegerField(default=0)
    def __str__(self): return f"{self.name} - {self.price} coins"
