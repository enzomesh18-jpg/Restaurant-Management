from django.contrib import admin
from django.utils.html import format_html
from .models import Customer, Order, OrderItem


class OrderItemInline(admin.TabularInline):
    """Inline display of order items"""
    model = OrderItem
    extra = 0
    readonly_fields = ['total_price']
    fields = ['menu_item', 'quantity', 'price', 'total_price']


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    """Admin interface for customers"""
    list_display = [
        'name', 'phone', 'email', 'total_orders',
        'total_spent', 'created_at'
    ]
    search_fields = ['name', 'phone', 'email']
    readonly_fields = ['total_orders', 'total_spent', 'created_at', 'updated_at']
    list_per_page = 50
    
    fieldsets = (
        ('Customer Information', {
            'fields': ('name', 'phone', 'email', 'address')
        }),
        ('Statistics', {
            'fields': ('total_orders', 'total_spent')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """Admin interface for orders"""
    list_display = [
        'id', 'customer_name', 'status_badge', 'item_count',
        'subtotal_display', 'total_display', 'created_at'
    ]
    list_filter = ['status', 'created_at']
    search_fields = ['customer__name', 'customer__phone', 'customer__email']
    readonly_fields = [
        'subtotal', 'total', 'item_count', 'created_at', 'updated_at'
    ]
    # list_editable = ['status']  # Disabled - using status_badge display method
    inlines = [OrderItemInline]
    date_hierarchy = 'created_at'
    list_per_page = 50
    
    fieldsets = (
        ('Order Information', {
            'fields': ('customer', 'status', 'notes')
        }),
        ('Pricing', {
            'fields': ('delivery_fee', 'subtotal', 'total')
        }),
        ('Order Details', {
            'fields': ('item_count',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def customer_name(self, obj):
        """Display customer name"""
        return obj.customer.name
    customer_name.short_description = 'Customer'
    customer_name.admin_order_field = 'customer__name'
    
    def status_badge(self, obj):
        """Display status with color badge"""
        colors = {
            'pending': '#ff9800',
            'confirmed': '#2196f3',
            'preparing': '#9c27b0',
            'ready': '#4caf50',
            'delivered': '#4caf50',
            'cancelled': '#f44336',
        }
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; '
            'border-radius: 3px; font-weight: bold;">{}</span>',
            colors.get(obj.status, '#666'),
            obj.get_status_display()
        )
    status_badge.short_description = 'Status'
    status_badge.admin_order_field = 'status'
    
    def subtotal_display(self, obj):
        """Display subtotal"""
        return f'KSh {obj.subtotal:,.2f}'
    subtotal_display.short_description = 'Subtotal'
    
    def total_display(self, obj):
        """Display total"""
        return format_html(
            '<strong>KSh {}</strong>',
            f'{obj.total:,.2f}'
        )
    total_display.short_description = 'Total'


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    """Admin interface for order items"""
    list_display = ['order_id', 'menu_item', 'quantity', 'price', 'total_price']
    list_filter = ['menu_item']
    search_fields = ['order__id', 'menu_item__name']
    readonly_fields = ['total_price']
    
    def order_id(self, obj):
        """Display order ID"""
        return f'Order #{obj.order.id}'
    order_id.short_description = 'Order'
