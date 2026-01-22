from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone
from menu.models import MenuItem


class Customer(models.Model):
    """Customer information"""
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['phone']),
            models.Index(fields=['email']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.phone}"
    
    @property
    def total_orders(self):
        """Get total number of orders"""
        return self.orders.count()
    
    @property
    def total_spent(self):
        """Calculate total amount spent"""
        return sum(order.total for order in self.orders.filter(status='completed'))


class Order(models.Model):
    """Customer orders"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('preparing', 'Preparing'),
        ('ready', 'Ready'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='orders'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )
    notes = models.TextField(blank=True)
    delivery_fee = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=200.00,
        validators=[MinValueValidator(0)]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"Order #{self.id} - {self.customer.name}"
    
    @property
    def subtotal(self):
        """Calculate subtotal of all items"""
        return sum(item.total_price for item in self.items.all())
    
    @property
    def total(self):
        """Calculate total including delivery fee"""
        return self.subtotal + self.delivery_fee
    
    @property
    def item_count(self):
        """Count total items in order"""
        return sum(item.quantity for item in self.items.all())
    
    def update_stock(self):
        """Update menu item stock based on order"""
        for item in self.items.all():
            item.menu_item.reduce_stock(item.quantity)


class OrderItem(models.Model):
    """Individual items in an order"""
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items'
    )
    menu_item = models.ForeignKey(
        MenuItem,
        on_delete=models.PROTECT,
        related_name='order_items'
    )
    quantity = models.IntegerField(
        validators=[MinValueValidator(1)]
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    
    class Meta:
        ordering = ['id']
    
    def __str__(self):
        return f"{self.quantity}x {self.menu_item.name}"
    
    @property
    def total_price(self):
        """Calculate total price for this item"""
        return self.quantity * self.price
    
    def save(self, *args, **kwargs):
        """Auto-set price from menu item if not provided"""
        if not self.price:
            self.price = self.menu_item.price
        super().save(*args, **kwargs)
