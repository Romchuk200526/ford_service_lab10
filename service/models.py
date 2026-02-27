from django.db import models

class Client(models.Model):
    company_name = models.CharField(max_length=100)
    account_num = models.CharField(max_length=50)
    phone = models.CharField(max_length=20)
    contact_person = models.CharField(max_length=100)

    def __str__(self):
        return self.company_name

class Car(models.Model):
    model = models.CharField(max_length=100)
    new_price = models.DecimalField(max_digits=10, decimal_places=2)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)

    def __str__(self):
        return self.model

class Repair(models.Model):
    start_date = models.DateField()
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    repair_type = models.CharField(max_length=100)
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)
    hours_needed = models.FloatField()

    def __str__(self):
        return f"{self.repair_type} - {self.car.model}"