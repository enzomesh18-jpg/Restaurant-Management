from django.db import models
# Create your models here.
class MenuItem(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=7, decimal_places=2)
    category = models.CharField(max_length=50)
    stock = models.IntegerField(default=50)

    def __str__(self):
        return self.name

from django.db import models

class MenuItem(models.Model):
    CATEGORY_CHOICES = [
        ('Drinks', 'Drinks'),
        ('Main', 'Main Dish'),
        ('Dessert', 'Dessert'),
        ('Snacks', 'Snacks'),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)

    def __str__(self):
        return self.name

    from django.db import models

    class MenuItem(models.Model):
        name = models.CharField(max_length=100)
        description = models.TextField()
        price = models.DecimalField(max_digits=10, decimal_places=2)
        created_at = models.DateTimeField(auto_now_add=True)

        def __str__(self):
            return self.name


