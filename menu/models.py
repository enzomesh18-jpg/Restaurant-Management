from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone


class Category(models.Model):
    """Menu item categories"""
    CATEGORY_CHOICES = [
        ('appetizers', 'Appetizers'),
        ('main', 'Main Course'),
        ('desserts', 'Desserts'),
        ('drinks', 'Drinks'),
    ]
    
    name = models.CharField(max_length=50, choices=CATEGORY_CHOICES, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']
    
    def __str__(self):
        return self.get_name_display()


class MenuItem(models.Model):
    """Restaurant menu items"""
    name = models.CharField(max_length=200)
    category = models.CharField(
        max_length=50,
        choices=Category.CATEGORY_CHOICES,
        default='main'
    )
    description = models.TextField()
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    stock = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0)]
    )
    image_url = models.URLField(max_length=500, blank=True)
    image = models.ImageField(upload_to='menu_items/', blank=True, null=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['category', 'name']
        indexes = [
            models.Index(fields=['category']),
            models.Index(fields=['is_available']),
        ]
    
    def __str__(self):
        return f"{self.name} - KSh {self.price}"
    
    @property
    def stock_status(self):
        """Return stock status"""
        if self.stock == 0:
            return 'out_of_stock'
        elif self.stock < 10:
            return 'low_stock'
        return 'in_stock'
    
    def reduce_stock(self, quantity):
        """Reduce stock by given quantity"""
        if self.stock >= quantity:
            self.stock -= quantity
            self.save()
            return True
        return False
    
    def increase_stock(self, quantity):
        """Increase stock by given quantity"""
        self.stock += quantity
        self.save()
