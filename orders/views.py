from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import timedelta
from .models import Customer, Order, OrderItem
from .serializers import (
    CustomerSerializer,
    OrderSerializer,
    OrderCreateSerializer,
    OrderItemSerializer
)


class CustomerViewSet(viewsets.ModelViewSet):
    """
    ViewSet for customers
    
    Endpoints:
    - GET /api/customers/ - List all customers
    - POST /api/customers/ - Create customer
    - GET /api/customers/{id}/ - Get customer details
    - PUT /api/customers/{id}/ - Update customer
    - GET /api/customers/{id}/orders/ - Get customer orders
    """
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    
    def get_queryset(self):
        """Filter queryset based on query parameters"""
        queryset = Customer.objects.all()
        
        # Search by name, phone, or email
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(phone__icontains=search) |
                Q(email__icontains=search)
            )
        
        return queryset
    
    @action(detail=True, methods=['get'])
    def orders(self, request, pk=None):
        """Get all orders for a specific customer"""
        customer = self.get_object()
        orders = customer.orders.all()
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)


class OrderViewSet(viewsets.ModelViewSet):
    """
    ViewSet for orders
    
    Endpoints:
    - GET /api/orders/ - List all orders
    - POST /api/orders/ - Create new order
    - GET /api/orders/{id}/ - Get order details
    - PUT /api/orders/{id}/ - Update order
    - PATCH /api/orders/{id}/status/ - Update order status
    - GET /api/orders/statistics/ - Get order statistics
    """
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    
    def get_queryset(self):
        """Filter queryset based on query parameters"""
        queryset = Order.objects.select_related('customer').prefetch_related('items')
        
        # Filter by status
        status_filter = self.request.query_params.get('status', None)
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        # Filter by customer
        customer_id = self.request.query_params.get('customer', None)
        if customer_id:
            queryset = queryset.filter(customer_id=customer_id)
        
        # Filter by date range
        date_from = self.request.query_params.get('date_from', None)
        date_to = self.request.query_params.get('date_to', None)
        
        if date_from:
            queryset = queryset.filter(created_at__gte=date_from)
        if date_to:
            queryset = queryset.filter(created_at__lte=date_to)
        
        return queryset
    
    def get_serializer_class(self):
        """Use different serializers for different actions"""
        if self.action == 'create':
            return OrderCreateSerializer
        return OrderSerializer
    
    @action(detail=True, methods=['patch'])
    def update_status(self, request, pk=None):
        """Update order status"""
        order = self.get_object()
        new_status = request.data.get('status')
        
        if new_status not in dict(Order.STATUS_CHOICES):
            return Response(
                {'error': 'Invalid status'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        order.status = new_status
        order.save()
        
        return Response({
            'message': f'Order status updated to {new_status}',
            'order': OrderSerializer(order).data
        })
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Get order statistics"""
        # Get date range (default to last 30 days)
        days = int(request.query_params.get('days', 30))
        start_date = timezone.now() - timedelta(days=days)
        
        orders = Order.objects.filter(created_at__gte=start_date)
        
        stats = {
            'total_orders': orders.count(),
            'pending_orders': orders.filter(status='pending').count(),
            'completed_orders': orders.filter(status='delivered').count(),
            'cancelled_orders': orders.filter(status='cancelled').count(),
            'total_revenue': sum(
                order.total for order in orders.exclude(status='cancelled')
            ),
            'orders_by_status': dict(
                orders.values('status').annotate(
                    count=Count('id')
                ).values_list('status', 'count')
            )
        }
        
        # Calculate average order value
        if stats['total_revenue'] > 0 and stats['total_orders'] > 0:
            stats['average_order_value'] = stats['total_revenue'] / stats['total_orders']
        else:
            stats['average_order_value'] = 0

        
        return Response(stats)
    
    @action(detail=False, methods=['get'])
    def recent(self, request):
        """Get recent orders (last 24 hours)"""
        last_24h = timezone.now() - timedelta(hours=24)
        recent_orders = self.queryset.filter(created_at__gte=last_24h)
        serializer = self.get_serializer(recent_orders, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def pending(self, request):
        """Get all pending orders"""
        pending_orders = self.queryset.filter(status='pending')
        serializer = self.get_serializer(pending_orders, many=True)
        return Response(serializer.data)
