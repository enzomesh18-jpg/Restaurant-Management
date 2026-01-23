from django.db import models
from menu.models import MenuItem
# Create your models here.
class Order(models.Model):
    customer_name = models.CharField(max_length=100)
    table_number = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default="Pending")

    def __str__(self):
        return f"Order {self.id} - Table {self.table_number}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.IntegerField()

    def subtotal(self):
        return self.menu_item.price * self.quantity



