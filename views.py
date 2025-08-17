from django.shortcuts import render
from inventory.models import InventoryService

def inventory_list(request):
    items = InventoryService.objects.all()
    return render(request, "inventory/index.html", {"items": items})
