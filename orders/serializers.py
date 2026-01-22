from rest_framework import serializers
from .models import Customer, Order, OrderItem
from menu.models import MenuItem


class CustomerSerializer(serializers.ModelSerializer):
    """Serializer for customers"""
    total_orders = serializers.ReadOnlyField()
    total_spent = serializers.ReadOnlyField()
    
    class Meta:
        model = Customer
        fields = [
            'id', 'name', 'phone', 'email', 'address',
            'total_orders', 'total_spent',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class OrderItemSerializer(serializers.ModelSerializer):
    """Serializer for order items"""
    menu_item_name = serializers.CharField(source='menu_item.name', read_only=True)
    menu_item_image = serializers.CharField(source='menu_item.image_url', read_only=True)
    total_price = serializers.ReadOnlyField()
    
    class Meta:
        model = OrderItem
        fields = [
            'id', 'menu_item', 'menu_item_name', 'menu_item_image',
            'quantity', 'price', 'total_price'
        ]


class OrderItemCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating order items"""
    
    class Meta:
        model = OrderItem
        fields = ['menu_item', 'quantity']
    
    def validate(self, data):
        """Validate stock availability"""
        menu_item = data['menu_item']
        quantity = data['quantity']
        
        if menu_item.stock < quantity:
            raise serializers.ValidationError(
                f"Not enough stock for {menu_item.name}. "
                f"Available: {menu_item.stock}, Requested: {quantity}"
            )
        
        return data


class OrderSerializer(serializers.ModelSerializer):
    """Serializer for orders"""
    customer_details = CustomerSerializer(source='customer', read_only=True)
    items = OrderItemSerializer(many=True, read_only=True)
    subtotal = serializers.ReadOnlyField()
    total = serializers.ReadOnlyField()
    item_count = serializers.ReadOnlyField()
    
    class Meta:
        model = Order
        fields = [
            'id', 'customer', 'customer_details', 'status', 'notes',
            'delivery_fee', 'items', 'subtotal', 'total', 'item_count',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class OrderCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating orders"""
    customer_name = serializers.CharField(write_only=True)
    customer_phone = serializers.CharField(write_only=True)
    customer_email = serializers.EmailField(write_only=True)
    customer_address = serializers.CharField(write_only=True)
    items = OrderItemCreateSerializer(many=True, write_only=True)
    
    class Meta:
        model = Order
        fields = [
            'customer_name', 'customer_phone', 'customer_email',
            'customer_address', 'notes', 'delivery_fee', 'items'
        ]
    
    def create(self, validated_data):
        """Create order with customer and items"""
        # Extract customer data
        customer_data = {
            'name': validated_data.pop('customer_name'),
            'phone': validated_data.pop('customer_phone'),
            'email': validated_data.pop('customer_email'),
            'address': validated_data.pop('customer_address'),
        }
        
        # Get or create customer
        customer, _ = Customer.objects.get_or_create(
            phone=customer_data['phone'],
            defaults=customer_data
        )
        
        # Extract items data
        items_data = validated_data.pop('items')
        
        # Create order
        order = Order.objects.create(customer=customer, **validated_data)
        
        # Create order items and update stock
        for item_data in items_data:
            menu_item = item_data['menu_item']
            quantity = item_data['quantity']
            
            # Create order item
            OrderItem.objects.create(
                order=order,
                menu_item=menu_item,
                quantity=quantity,
                price=menu_item.price
            )
            
            # Reduce stock
            menu_item.reduce_stock(quantity)
        
        return order
