"""
URL configuration for my_restaurant project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import routers

# API Router
api_router = routers.DefaultRouter()

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),
    
    # API endpoints
    path('api/menu/', include('menu.urls')),
    path('api/orders/', include('orders.urls')),
    path('api/', include('customers.urls')),
    
    # API Root
    path('api/', include(api_router.urls)),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Admin site customization
admin.site.site_header = "Savory Haven Administration"
admin.site.site_title = "Restaurant Management"
admin.site.index_title = "Welcome to Savory Haven Admin Panel"
