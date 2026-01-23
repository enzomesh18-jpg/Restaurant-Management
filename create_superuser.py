"""
Script to create a superuser for the Restaurant Management System
"""
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'my_restaurant.settings')
django.setup()

from django.contrib.auth.models import User

def create_superuser():
    """Create a superuser if one doesn't exist"""
    
    # Check if superuser already exists
    if User.objects.filter(is_superuser=True).exists():
        print("✅ Superuser already exists!")
        superusers = User.objects.filter(is_superuser=True)
        for user in superusers:
            print(f"   Username: {user.username}")
        print("\nYou can use these credentials to login to /admin/")
        return
    
    # Create superuser
    print("Creating superuser...")
    username = input("Enter username (default: admin): ").strip() or "admin"
    email = input("Enter email (default: admin@savoryhaven.com): ").strip() or "admin@savoryhaven.com"
    password = input("Enter password (default: admin123): ").strip() or "admin123"
    
    try:
        user = User.objects.create_superuser(
            username=username,
            email=email,
            password=password
        )
        print(f"\n✅ Superuser '{username}' created successfully!")
        print(f"   Email: {email}")
        print(f"   Password: {password}")
        print(f"\nYou can now login at: http://127.0.0.1:8000/admin/")
    except Exception as e:
        print(f"\n❌ Error creating superuser: {e}")

if __name__ == '__main__':
    create_superuser()
