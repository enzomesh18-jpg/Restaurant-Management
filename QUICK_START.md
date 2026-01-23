# 🚀 Quick Start Guide - Savory Haven Restaurant

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Backend Setup

### 1. Create Virtual Environment (Recommended)

```bash
cd c:\Users\jamal\Downloads\my_restaurant-Main
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on Mac/Linux
# source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Database Migrations

```bash
python manage.py makemigrations menu orders customers
python manage.py migrate
```

### 4. Create Superuser (Admin Access)

```bash
python manage.py createsuperuser
```
Follow the prompts to create admin credentials.

### 5. Load Sample Data (Optional)

```bash
python manage.py shell
```

Then paste this code:
```python
from menu.models import MenuItem
from customers.models import Review, InventoryItem

# Create sample menu items
MenuItem.objects.create(
    name="Grilled Salmon",
    category="main",
    price=1200,
    description="Fresh Atlantic salmon grilled to perfection with lemon butter sauce",
    stock=15,
    image_url="https://images.unsplash.com/photo-1467003909585-2f8a72700288?w=400&h=300&fit=crop"
)

MenuItem.objects.create(
    name="Beef Burger Deluxe",
    category="main",
    price=850,
    description="Premium beef patty with aged cheddar, crispy bacon, and special sauce",
    stock=25,
    image_url="https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400&h=300&fit=crop"
)

MenuItem.objects.create(
    name="Caesar Salad",
    category="appetizers",
    price=450,
    description="Crisp romaine lettuce, parmesan cheese, croutons, and Caesar dressing",
    stock=30,
    image_url="https://images.unsplash.com/photo-1546793665-c74683f339c1?w=400&h=300&fit=crop"
)

MenuItem.objects.create(
    name="Chocolate Lava Cake",
    category="desserts",
    price=400,
    description="Warm chocolate cake with molten center, served with vanilla ice cream",
    stock=12,
    image_url="https://images.unsplash.com/photo-1624353365286-3f8d62daad51?w=400&h=300&fit=crop"
)

MenuItem.objects.create(
    name="Fresh Smoothie",
    category="drinks",
    price=350,
    description="Tropical fruit smoothie with mango, pineapple, and passion fruit",
    stock=40,
    image_url="https://images.unsplash.com/photo-1505252585461-04db1eb84625?w=400&h=300&fit=crop"
)

# Create sample reviews
Review.objects.create(
    customer_name="Sarah Johnson",
    rating=5,
    comment="Absolutely amazing food! The salmon was cooked to perfection!"
)

Review.objects.create(
    customer_name="Michael Chen",
    rating=4,
    comment="Great atmosphere and delicious food. Will definitely come back!"
)

# Create sample inventory
InventoryItem.objects.create(
    name="Tomatoes",
    category="vegetables",
    quantity=45,
    unit="kg",
    min_level=20
)

InventoryItem.objects.create(
    name="Chicken Breast",
    category="meat",
    quantity=15,
    unit="kg",
    min_level=20
)

InventoryItem.objects.create(
    name="Olive Oil",
    category="others",
    quantity=25,
    unit="liters",
    min_level=10
)

print("Sample data loaded successfully!")
exit()
```

### 6. Start the Django Server

```bash
python manage.py runserver
```

The API will be available at: **http://127.0.0.1:8000/**

## Frontend Setup

### Option 1: Open Directly (Simple)

Simply open `index.html` in your web browser!

The frontend will automatically:
- Try to connect to the Django backend at `http://127.0.0.1:8000/api`
- Fall back to local storage if the backend is unavailable

### Option 2: Use a Local Server (Recommended)

Using Python:
```bash
cd c:\Users\jamal\Downloads\my_restaurant-Main
python -m http.server 3000
```

Then open: **http://localhost:3000**

## API Endpoints

### Menu
- `GET /api/menu/items/` - List all menu items
- `POST /api/menu/items/` - Create new menu item
- `GET /api/menu/items/{id}/` - Get menu item details
- `PUT /api/menu/items/{id}/` - Update menu item
- `DELETE /api/menu/items/{id}/` - Delete menu item
- `GET /api/menu/items/categories/` - Get all categories
- `GET /api/menu/items/low_stock/` - Get low stock items

### Orders
- `GET /api/orders/orders/` - List all orders
- `POST /api/orders/orders/` - Create new order
- `GET /api/orders/orders/{id}/` - Get order details
- `PATCH /api/orders/orders/{id}/update_status/` - Update order status
- `GET /api/orders/orders/statistics/` - Get order statistics
- `GET /api/orders/orders/pending/` - Get pending orders

### Customers
- `GET /api/orders/customers/` - List all customers
- `POST /api/orders/customers/` - Create customer
- `GET /api/orders/customers/{id}/orders/` - Get customer orders

### Reviews
- `GET /api/reviews/` - List all reviews
- `POST /api/reviews/` - Create new review
- `GET /api/reviews/statistics/` - Get review statistics

### Inventory
- `GET /api/inventory/` - List all inventory items
- `POST /api/inventory/` - Create new inventory item
- `POST /api/inventory/{id}/update_quantity/` - Update quantity
- `GET /api/inventory/low_stock/` - Get low stock items
- `GET /api/inventory/alerts/` - Get items needing reorder

## Admin Panel

Access the Django admin panel at: **http://127.0.0.1:8000/admin/**

Use the superuser credentials you created earlier.

## Troubleshooting

### Backend Issues

**"No module named 'rest_framework'"**
```bash
pip install djangorestframework
```

**"No module named 'corsheaders'"**
```bash
pip install django-cors-headers
```

### Frontend Issues

**CORS Errors**
Make sure the Django server is running and CORS is properly configured in `settings.py`.

**API Connection Failed**
If the backend is unavailable, the frontend will automatically use localStorage mode.

## Development Tips

1. **Console Helpers** - Open browser console and use:
   - `getAllOrders()` - View all orders
   - `getInventoryAlerts()` - View low stock items
   - `exportData()` - Export all data
   - `syncData()` - Refresh data from API

2. **API Testing** - Use the browsable API at `http://127.0.0.1:8000/api/`

3. **Check API Status** - The frontend logs connection status to console

---

**Built with ❤️ for efficient restaurant management**
