from django.contrib import admin
from django.utils.html import format_html
from .models import Review, InventoryItem


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    """Admin interface for reviews"""
    list_display = [
        'customer_name', 'rating_stars', 'is_approved',
        'created_at'
    ]
    list_filter = ['rating', 'is_approved', 'created_at']
    search_fields = ['customer_name', 'customer_email', 'comment']
    list_editable = ['is_approved']
    readonly_fields = ['star_display', 'created_at']
    date_hierarchy = 'created_at'
    list_per_page = 50
    
    fieldsets = (
        ('Customer Information', {
            'fields': ('customer_name', 'customer_email')
        }),
        ('Review', {
            'fields': ('rating', 'star_display', 'comment')
        }),
        ('Moderation', {
            'fields': ('is_approved',)
        }),
        ('Timestamp', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def rating_stars(self, obj):
        """Display rating as stars"""
        filled = '★' * obj.rating
        empty = '☆' * (5 - obj.rating)
        return format_html(
            '<span style="color: #ff9800; font-size: 18px;">{}{}</span>',
            filled, empty
        )
    rating_stars.short_description = 'Rating'
    rating_stars.admin_order_field = 'rating'
    
    actions = ['approve_reviews', 'disapprove_reviews']
    
    def approve_reviews(self, request, queryset):
        """Bulk approve reviews"""
        count = queryset.update(is_approved=True)
        self.message_user(request, f'{count} review(s) approved.')
    approve_reviews.short_description = 'Approve selected reviews'
    
    def disapprove_reviews(self, request, queryset):
        """Bulk disapprove reviews"""
        count = queryset.update(is_approved=False)
        self.message_user(request, f'{count} review(s) disapproved.')
    disapprove_reviews.short_description = 'Disapprove selected reviews'


from django.db.models import Case, When, Value, IntegerField, F

@admin.register(InventoryItem)
class InventoryItemAdmin(admin.ModelAdmin):
    """Admin interface for inventory items"""
    list_display = [
        'name', 'category', 'quantity_display', 'unit',
        'min_level', 'status_badge', 'last_restock_date'
    ]
    list_filter = ['category', 'last_restock_date']
    search_fields = ['name']
    readonly_fields = ['status', 'needs_reorder', 'last_restock_date', 'created_at', 'updated_at']
    list_per_page = 50
    
    fieldsets = (
        ('Item Information', {
            'fields': ('name', 'category')
        }),
        ('Stock Information', {
            'fields': ('quantity', 'unit', 'min_level', 'status', 'needs_reorder')
        }),
        ('Restock Information', {
            'fields': ('last_restock_date',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def quantity_display(self, obj):
        """Display quantity with unit"""
        return f'{obj.quantity} {obj.unit}'
    quantity_display.short_description = 'Quantity'
    quantity_display.admin_order_field = 'quantity'
    
    def status_badge(self, obj):
        """Display status with color badge"""
        status = obj.status
        colors = {
            'in_stock': '#4caf50',
            'low_stock': '#ff9800',
            'out_of_stock': '#f44336',
        }
        labels = {
            'in_stock': 'In Stock',
            'low_stock': 'Low Stock',
            'out_of_stock': 'Out of Stock',
        }
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; '
            'border-radius: 3px; font-weight: bold;">{}</span>',
            colors.get(status, '#666'),
            labels.get(status, status)
        )
    status_badge.short_description = 'Status'
    
    def get_queryset(self, request):
        """Order by status (out of stock first)"""
        qs = super().get_queryset(request)
        return qs.annotate(
            status_order=Case(
                When(quantity=0, then=Value(0)),
                When(quantity__lte=F('min_level'), then=Value(1)),
                default=Value(2),
                output_field=IntegerField(),
            )
        ).order_by('status_order', 'name')
