from django.shortcuts import render, redirect, get_object_or_404
from .models import MenuItem
from .forms import MenuItemForm

def menu_list(request):
    items = MenuItem.objects.all()
    return render(request, "menu_list.html", {"items": items})


def add_menu_item(request):
    if request.method == "POST":
        form = MenuItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('menu')
    else:
        form = MenuItemForm()
    return render(request, "add_menu_item.html", {"form": form})


def edit_menu_item(request, id):
    item = get_object_or_404(MenuItem, id=id)
    if request.method == "POST":
        form = MenuItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('menu')
    else:
        form = MenuItemForm(instance=item)
    return render(request, "edit_menu_item.html", {"form": form, "item": item})

def home(request):
    items = MenuItem.objects.all()
    return render(request, "menu/home.html", {"items": items})
from django.shortcuts import render, redirect
from .models import MenuItem
from .forms import MenuItemForm   # you will create this next

def menu_list(request):
    items = MenuItem.objects.all()
    return render(request, 'menu.html', {'menu_items': items})

def add_menu_item(request):
    if request.method == 'POST':
        form = MenuItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('menu')     # redirects to menu list page
    else:
        form = MenuItemForm()

    return render(request, 'add_item.html', {'form': form})
def home(request):
    return render(request, 'home.html')
