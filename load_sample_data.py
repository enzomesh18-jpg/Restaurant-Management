"""
Sample data loader for Savory Haven Restaurant
Run with: python manage.py shell < load_sample_data.py
Or: python manage.py runscript load_sample_data (if django-extensions is installed)
"""

import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'my_restaurant.settings')
django.setup()

from menu.models import MenuItem
from customers.models import Review, InventoryItem
from orders.models import Customer

def load_sample_data():
    print("Loading sample data...")
    
    # Clear existing data (optional)
    # MenuItem.objects.all().delete()
    # Review.objects.all().delete()
    # InventoryItem.objects.all().delete()
    
    # ========================================
    # MENU ITEMS
    # ========================================
    
    menu_items_data = [
        {
            "name": "Grilled Salmon",
            "category": "main",
            "price": 1200,
            "description": "Fresh Atlantic salmon grilled to perfection with lemon butter sauce, served with roasted vegetables",
            "stock": 15,
            "image_url": "https://images.unsplash.com/photo-1467003909585-2f8a72700288?w=400&h=300&fit=crop"
        },
        {
            "name": "Beef Burger Deluxe",
            "category": "main",
            "price": 850,
            "description": "Premium beef patty with aged cheddar, crispy bacon, caramelized onions, and special sauce",
            "stock": 25,
            "image_url": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400&h=300&fit=crop"
        },
        {
            "name": "Caesar Salad",
            "category": "appetizers",
            "price": 450,
            "description": "Crisp romaine lettuce, parmesan cheese, croutons, and classic Caesar dressing",
            "stock": 30,
            "image_url": "https://images.unsplash.com/photo-1546793665-c74683f339c1?w=400&h=300&fit=crop"
        },
        {
            "name": "Margherita Pizza",
            "category": "main",
            "price": 950,
            "description": "Traditional Italian pizza with fresh mozzarella, tomatoes, and basil on thin crust",
            "stock": 20,
            "image_url": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=400&h=300&fit=crop"
        },
        {
            "name": "Chicken Wings",
            "category": "appetizers",
            "price": 550,
            "description": "Crispy buffalo wings with blue cheese dip and celery sticks",
            "stock": 8,
            "image_url": "https://images.unsplash.com/photo-1608039755401-742074f0548d?w=400&h=300&fit=crop"
        },
        {
            "name": "Chocolate Lava Cake",
            "category": "desserts",
            "price": 400,
            "description": "Warm chocolate cake with molten center, served with vanilla ice cream",
            "stock": 12,
            "image_url": "https://images.unsplash.com/photo-1624353365286-3f8d62daad51?w=400&h=300&fit=crop"
        },
        {
            "name": "Tiramisu",
            "category": "desserts",
            "price": 450,
            "description": "Classic Italian dessert with espresso-soaked ladyfingers and mascarpone cream",
            "stock": 12,
            "image_url": "https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=400&h=300&fit=crop"
        },
        {
            "name": "Fresh Smoothie",
            "category": "drinks",
            "price": 350,
            "description": "Tropical fruit smoothie with mango, pineapple, and passion fruit",
            "stock": 40,
            "image_url": "https://images.unsplash.com/photo-1505252585461-04db1eb84625?w=400&h=300&fit=crop"
        },
        {
            "name": "Espresso",
            "category": "drinks",
            "price": 200,
            "description": "Rich Italian espresso made from premium Arabica beans",
            "stock": 50,
            "image_url": "https://images.unsplash.com/photo-1510591509098-f4fdc6d0ff04?w=400&h=300&fit=crop"
        },
        {
            "name": "Pasta Carbonara",
            "category": "main",
            "price": 750,
            "description": "Creamy pasta with pancetta, egg, parmesan, and black pepper",
            "stock": 18,
            "image_url": "https://images.unsplash.com/photo-1612874742237-6526221588e3?w=400&h=300&fit=crop"
        }
    ]
    
    for item_data in menu_items_data:
        item, created = MenuItem.objects.get_or_create(
            name=item_data["name"],
            defaults=item_data
        )
        if created:
            print(f"  Created menu item: {item.name}")
        else:
            print(f"  Menu item already exists: {item.name}")
    
    # ========================================
    # REVIEWS
    # ========================================
    
    reviews_data = [
        {
            "customer_name": "Sarah Johnson",
            "rating": 5,
            "comment": "Absolutely amazing food! The salmon was cooked to perfection and the service was exceptional.",
        },
        {
            "customer_name": "Michael Chen",
            "rating": 4,
            "comment": "Great atmosphere and delicious food. The burger was fantastic, will definitely come back!",
        },
        {
            "customer_name": "Emma Wilson",
            "rating": 5,
            "comment": "Best Italian restaurant in town! The tiramisu is to die for. Highly recommended!",
        },
        {
            "customer_name": "David Brown",
            "rating": 4,
            "comment": "Fresh ingredients and creative menu. The online ordering system made it so convenient!",
        }
    ]
    
    for review_data in reviews_data:
        review, created = Review.objects.get_or_create(
            customer_name=review_data["customer_name"],
            comment=review_data["comment"],
            defaults=review_data
        )
        if created:
            print(f"  Created review by: {review.customer_name}")
        else:
            print(f"  Review already exists by: {review.customer_name}")
    
    # ========================================
    # INVENTORY ITEMS
    # ========================================
    
    inventory_data = [
        {
            "name": "Tomatoes",
            "category": "vegetables",
            "quantity": 45,
            "unit": "kg",
            "min_level": 20
        },
        {
            "name": "Chicken Breast",
            "category": "meat",
            "quantity": 15,
            "unit": "kg",
            "min_level": 20
        },
        {
            "name": "Mozzarella Cheese",
            "category": "dairy",
            "quantity": 8,
            "unit": "kg",
            "min_level": 10
        },
        {
            "name": "Olive Oil",
            "category": "others",
            "quantity": 25,
            "unit": "liters",
            "min_level": 10
        },
        {
            "name": "Fresh Salmon",
            "category": "meat",
            "quantity": 12,
            "unit": "kg",
            "min_level": 15
        },
        {
            "name": "Pasta",
            "category": "grains",
            "quantity": 30,
            "unit": "kg",
            "min_level": 15
        }
    ]
    
    for inv_data in inventory_data:
        item, created = InventoryItem.objects.get_or_create(
            name=inv_data["name"],
            defaults=inv_data
        )
        if created:
            print(f"  Created inventory item: {item.name}")
        else:
            print(f"  Inventory item already exists: {item.name}")
    
    print("\n✅ Sample data loaded successfully!")
    print(f"   Menu Items: {MenuItem.objects.count()}")
    print(f"   Reviews: {Review.objects.count()}")
    print(f"   Inventory Items: {InventoryItem.objects.count()}")


if __name__ == "__main__":
    load_sample_data()
