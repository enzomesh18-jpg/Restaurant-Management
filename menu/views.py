from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import MenuItem
from .serializers import (
    MenuItemSerializer,
    MenuItemCreateSerializer,
    MenuItemUpdateStockSerializer
)


class MenuItemViewSet(viewsets.ModelViewSet):
    """
    ViewSet for menu items
    
    Endpoints:
    - GET /api/menu/ - List all menu items
    - POST /api/menu/ - Create new menu item
    - GET /api/menu/{id}/ - Get specific menu item
    - PUT /api/menu/{id}/ - Update menu item
    - PATCH /api/menu/{id}/ - Partial update
    - DELETE /api/menu/{id}/ - Delete menu item
    - GET /api/menu/category/{category}/ - Filter by category
    - POST /api/menu/{id}/update_stock/ - Update stock
    """
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    
    def get_queryset(self):
        """Filter queryset based on query parameters"""
        queryset = MenuItem.objects.all()
        
        # Filter by category
        category = self.request.query_params.get('category', None)
        if category:
            queryset = queryset.filter(category=category)
        
        # Filter by availability
        available = self.request.query_params.get('available', None)
        if available is not None:
            is_available = available.lower() in ['true', '1', 'yes']
            queryset = queryset.filter(is_available=is_available)
        
        # Search by name
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) | Q(description__icontains=search)
            )
        
        return queryset
    
    def get_serializer_class(self):
        """Use different serializers for different actions"""
        if self.action == 'create':
            return MenuItemCreateSerializer
        return MenuItemSerializer
    
    @action(detail=False, methods=['get'])
    def categories(self, request):
        """Get all available categories"""
        from .models import Category
        categories = [
            {'value': choice[0], 'label': choice[1]}
            for choice in Category.CATEGORY_CHOICES
        ]
        return Response(categories)
    
    @action(detail=True, methods=['post'])
    def update_stock(self, request, pk=None):
        """Update stock for a menu item"""
        menu_item = self.get_object()
        serializer = MenuItemUpdateStockSerializer(data=request.data)
        
        if serializer.is_valid():
            menu_item.stock = serializer.validated_data['quantity']
            menu_item.save()
            return Response({
                'message': 'Stock updated successfully',
                'item': MenuItemSerializer(menu_item).data
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def low_stock(self, request):
        """Get items with low stock"""
        low_stock_items = MenuItem.objects.filter(stock__lt=10, stock__gt=0)
        serializer = self.get_serializer(low_stock_items, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def out_of_stock(self, request):
        """Get out of stock items"""
        out_of_stock_items = MenuItem.objects.filter(stock=0)
        serializer = self.get_serializer(out_of_stock_items, many=True)
        return Response(serializer.data)
