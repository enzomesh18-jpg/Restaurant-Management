from django.db import models


class Customer(models.Model):
    """Extended customer model for the customers app"""
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.phone}"


class Review(models.Model):
    """Customer reviews and feedback"""
    customer_name = models.CharField(max_length=200)
    customer_email = models.EmailField(blank=True)
    rating = models.IntegerField(
        choices=[(i, f"{i} Star{'s' if i > 1 else ''}") for i in range(1, 6)]
    )
    comment = models.TextField()
    is_approved = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['rating']),
            models.Index(fields=['is_approved']),
        ]
    
    def __str__(self):
        return f"{self.customer_name} - {self.rating} stars"
    
    @property
    def star_display(self):
        """Return star rating as string"""
        return '★' * self.rating + '☆' * (5 - self.rating)


class InventoryCategory(models.Model):
    """Inventory item categories"""
    CATEGORY_CHOICES = [
        ('vegetables', 'Vegetables'),
        ('meat', 'Meat & Poultry'),
        ('dairy', 'Dairy'),
        ('grains', 'Grains'),
        ('spices', 'Spices'),
        ('beverages', 'Beverages'),
        ('others', 'Others'),
    ]
    
    name = models.CharField(max_length=50, choices=CATEGORY_CHOICES, unique=True)
    
    class Meta:
        verbose_name_plural = 'Inventory Categories'
    
    def __str__(self):
        return self.get_name_display()


class InventoryItem(models.Model):
    """Restaurant inventory items"""
    name = models.CharField(max_length=200)
    category = models.CharField(
        max_length=50,
        choices=InventoryCategory.CATEGORY_CHOICES,
        default='others'
    )
    quantity = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )
    unit = models.CharField(max_length=50)  # kg, liters, pieces, etc.
    min_level = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=10
    )
    last_restock_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['category', 'name']
        indexes = [
            models.Index(fields=['category']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.quantity} {self.unit}"
    
    @property
    def status(self):
        """Return inventory status"""
        if self.quantity == 0:
            return 'out_of_stock'
        elif self.quantity <= self.min_level:
            return 'low_stock'
        return 'in_stock'
    
    @property
    def needs_reorder(self):
        """Check if item needs reordering"""
        return self.quantity <= self.min_level
    
    def add_stock(self, amount):
        """Add stock to inventory"""
        self.quantity += amount
        self.last_restock_date = timezone.now()
        self.save()
    
    def remove_stock(self, amount):
        """Remove stock from inventory"""
        if self.quantity >= amount:
            self.quantity -= amount
            self.save()
            return True
        return False


from django.utils import timezone
