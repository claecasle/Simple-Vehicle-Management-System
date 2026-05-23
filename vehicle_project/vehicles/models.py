from django.db import models

# Parent model
class Vehicle(models.Model):
    brand = models.CharField(max_length=100)
    price = models.FloatField()

    def vehicle_info(self):
        return f"{self.brand} costs {self.price}"

    def __str__(self):
        return self.brand

# Child model: Car
class Car(Vehicle):
    doors = models.IntegerField()

    # Override the parent method
    def vehicle_info(self):
        return f"{self.brand} Car with {self.doors} doors costs {self.price}"

# Child model: Motorcycle
class Motorcycle(Vehicle):
    helmet_included = models.BooleanField(default=False)

    # Override the parent method
    def vehicle_info(self):
        return f"{self.brand} Motorcycle costs {self.price}"