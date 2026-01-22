from django.urls import path
from .views import menu_list

urlpatterns = [
    path('', menu_list, name="menu"),
]

from django.urls import path
from .views import menu_list, add_menu_item, edit_menu_item

urlpatterns = [
    path('', menu_list, name="menu"),
    path('add/', add_menu_item, name="add_menu_item"),
    path('edit/<int:id>/', edit_menu_item, name="edit_menu_item"),
]
from django.urls import path
from . import views

urlpatterns = [
    path("", views.menu_list, name="menu"),
    path("add/", views.add_menu_item, name="add_menu_item"),
    path("edit/<int:id>/", views.edit_menu_item, name="edit_menu_item"),
]
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),       # homepage
    path("menu/", views.menu_list, name="menu"),
    path("add/", views.add_menu_item, name="add_menu_item"),
    path("edit/<int:id>/", views.edit_menu_item, name="edit_menu_item"),
]
from django.urls import path
from .views import menu_list, add_menu_item

urlpatterns = [
    path('', menu_list, name='menu'),
    path('add/', add_menu_item, name='add_menu_item'),
]
from django.urls import path
from . import views



urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_menu_item, name='add_menu_item'),
    ]