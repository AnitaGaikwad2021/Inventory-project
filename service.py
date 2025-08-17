from .models import Inventory

class InventoryService:
    def get_items(self):
        return Inventory.objects.all()
