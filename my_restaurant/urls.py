from django.contrib import admin
from django.urls import path, include, reverse_lazy
from django.views.generic import TemplateView
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import routers
from customers.views import SignUpView

# API Router
api_router = routers.DefaultRouter()

urlpatterns = [
    # Home
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    
    # Debug (remove in production)
    path('csrf-debug/', TemplateView.as_view(template_name='csrf_debug.html'), name='csrf_debug'),
    
    # Authentication
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('signup/', SignUpView.as_view(), name='signup'),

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
