from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import Review, InventoryItem
from .serializers import (
    ReviewSerializer,
    ReviewCreateSerializer,
    InventoryItemSerializer,
    InventoryItemUpdateSerializer
)



from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('home')
    template_name = 'signup.html'
    
    def form_valid(self, form):
        # Auto-login the user after successful sign up
        valid = super().form_valid(form)
        login(self.request, self.object)
        return valid


class ReviewViewSet(viewsets.ModelViewSet):
    """
    ViewSet for customer reviews
    
    Endpoints:
    - GET /api/reviews/ - List all approved reviews
    - POST /api/reviews/ - Create new review
    - GET /api/reviews/{id}/ - Get review details
    - PUT /api/reviews/{id}/ - Update review
    - DELETE /api/reviews/{id}/ - Delete review
    - PATCH /api/reviews/{id}/approve/ - Approve review
    - GET /api/reviews/statistics/ - Get review statistics
    """
    queryset = Review.objects.filter(is_approved=True)
    serializer_class = ReviewSerializer
    
    def get_queryset(self):
        """Filter queryset based on query parameters"""
        queryset = Review.objects.all()
        
        # Filter by approval status
        show_all = self.request.query_params.get('show_all', 'false')
        if show_all.lower() != 'true':
            queryset = queryset.filter(is_approved=True)
        
        # Filter by rating
        min_rating = self.request.query_params.get('min_rating', None)
        if min_rating:
            queryset = queryset.filter(rating__gte=int(min_rating))
        
        return queryset
    
    def get_serializer_class(self):
        """Use different serializers for different actions"""
        if self.action == 'create':
            return ReviewCreateSerializer
        return ReviewSerializer
    
    @action(detail=True, methods=['patch'])
    def approve(self, request, pk=None):
        """Approve a review"""
        review = self.get_object()
        review.is_approved = True
        review.save()
        return Response({
            'message': 'Review approved',
            'review': ReviewSerializer(review).data
        })
    
    @action(detail=True, methods=['patch'])
    def disapprove(self, request, pk=None):
        """Disapprove a review"""
        review = self.get_object()
        review.is_approved = False
        review.save()
        return Response({
            'message': 'Review disapproved',
            'review': ReviewSerializer(review).data
        })
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Get review statistics"""
        reviews = Review.objects.filter(is_approved=True)
        
        total = reviews.count()
        if total == 0:
            return Response({
                'total_reviews': 0,
                'average_rating': 0,
                'rating_distribution': {}
            })
        
        # Calculate average rating
        total_rating = sum(review.rating for review in reviews)
        average_rating = total_rating / total
        
        # Rating distribution
        rating_dist = {}
        for i in range(1, 6):
            rating_dist[f"{i}_star"] = reviews.filter(rating=i).count()
        
        return Response({
            'total_reviews': total,
            'average_rating': round(average_rating, 2),
            'rating_distribution': rating_dist
        })


class InventoryItemViewSet(viewsets.ModelViewSet):
    """
    ViewSet for inventory items
    
    Endpoints:
    - GET /api/inventory/ - List all inventory items
    - POST /api/inventory/ - Create new inventory item
    - GET /api/inventory/{id}/ - Get inventory item details
    - PUT /api/inventory/{id}/ - Update inventory item
    - DELETE /api/inventory/{id}/ - Delete inventory item
    - POST /api/inventory/{id}/update_quantity/ - Update quantity
    - GET /api/inventory/low_stock/ - Get low stock items
    - GET /api/inventory/alerts/ - Get items needing reorder
    """
    queryset = InventoryItem.objects.all()
    serializer_class = InventoryItemSerializer
    
    def get_queryset(self):
        """Filter queryset based on query parameters"""
        queryset = InventoryItem.objects.all()
        
        # Filter by category
        category = self.request.query_params.get('category', None)
        if category:
            queryset = queryset.filter(category=category)
        
        # Filter by status
        status_filter = self.request.query_params.get('status', None)
        if status_filter == 'low_stock':
            queryset = [item for item in queryset if item.status == 'low_stock']
        elif status_filter == 'out_of_stock':
            queryset = queryset.filter(quantity=0)
        
        # Search by name
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(name__icontains=search)
        
        return queryset
    
    @action(detail=True, methods=['post'])
    def update_quantity(self, request, pk=None):
        """Update inventory quantity"""
        item = self.get_object()
        serializer = InventoryItemUpdateSerializer(data=request.data)
        
        if serializer.is_valid():
            amount = serializer.validated_data['amount']
            action_type = serializer.validated_data['action']
            
            if action_type == 'add':
                item.add_stock(amount)
                message = f'Added {amount} {item.unit} to inventory'
            else:  # remove
                success = item.remove_stock(amount)
                if not success:
                    return Response(
                        {'error': 'Not enough stock to remove'},
                        status=status.HTTP_400_BAD_REQUEST
                    )
                message = f'Removed {amount} {item.unit} from inventory'
            
            return Response({
                'message': message,
                'item': InventoryItemSerializer(item).data
            })
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def low_stock(self, request):
        """Get items with low stock"""
        low_stock_items = [
            item for item in self.queryset.all()
            if item.status in ['low_stock', 'out_of_stock']
        ]
        serializer = self.get_serializer(low_stock_items, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def alerts(self, request):
        """Get items that need reordering"""
        items_to_reorder = [
            item for item in self.queryset.all()
            if item.needs_reorder
        ]
        serializer = self.get_serializer(items_to_reorder, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def categories(self, request):
        """Get all inventory categories"""
        from .models import InventoryCategory
        categories = [
            {'value': choice[0], 'label': choice[1]}
            for choice in InventoryCategory.CATEGORY_CHOICES
        ]
        return Response(categories)
