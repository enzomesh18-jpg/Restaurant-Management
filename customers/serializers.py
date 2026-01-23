from rest_framework import serializers
from .models import Review, InventoryItem


class ReviewSerializer(serializers.ModelSerializer):
    """Serializer for reviews"""
    star_display = serializers.ReadOnlyField()
    
    class Meta:
        model = Review
        fields = [
            'id', 'customer_name', 'customer_email', 'rating',
            'comment', 'star_display', 'is_approved', 'created_at'
        ]
        read_only_fields = ['created_at']


class ReviewCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating reviews"""
    
    class Meta:
        model = Review
        fields = ['customer_name', 'customer_email', 'rating', 'comment']
    
    def validate_rating(self, value):
        """Validate rating is between 1 and 5"""
        if value < 1 or value > 5:
            raise serializers.ValidationError("Rating must be between 1 and 5")
        return value


class InventoryItemSerializer(serializers.ModelSerializer):
    """Serializer for inventory items"""
    status = serializers.ReadOnlyField()
    needs_reorder = serializers.ReadOnlyField()
    
    class Meta:
        model = InventoryItem
        fields = [
            'id', 'name', 'category', 'quantity', 'unit',
            'min_level', 'status', 'needs_reorder',
            'last_restock_date', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'last_restock_date']


class InventoryItemUpdateSerializer(serializers.Serializer):
    """Serializer for updating inventory quantity"""
    amount = serializers.DecimalField(max_digits=10, decimal_places=2)
    action = serializers.ChoiceField(choices=['add', 'remove'])
    
    def validate_amount(self, value):
        """Validate amount is positive"""
        if value <= 0:
            raise serializers.ValidationError("Amount must be positive")
        return value
