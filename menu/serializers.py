from rest_framework import serializers
from .models import MenuItem


class MenuItemSerializer(serializers.ModelSerializer):
    """Serializer for menu items"""
    stock_status = serializers.ReadOnlyField()
    
    class Meta:
        model = MenuItem
        fields = [
            'id', 'name', 'category', 'description', 'price',
            'stock', 'stock_status', 'image_url', 'image',
            'is_available', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class MenuItemCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating menu items"""
    
    class Meta:
        model = MenuItem
        fields = [
            'name', 'category', 'description', 'price',
            'stock', 'image_url', 'image', 'is_available'
        ]


class MenuItemUpdateStockSerializer(serializers.Serializer):
    """Serializer for updating stock"""
    quantity = serializers.IntegerField(min_value=0)
