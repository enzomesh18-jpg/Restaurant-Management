from django.db import models
# Create your models here.
class Reservation(models.Model):
    customer_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    date = models.DateField()
    time = models.TimeField()
    guests = models.IntegerField()

    def __str__(self):
        return f"{self.customer_name} ({self.date})"



