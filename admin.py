from django.contrib import admin
from inventory.models import InventoryService
# Register your models here.
class InventoryServiceAdmin(admin.ModelAdmin):
    list_display = ("InventoryID","Name","Description")

admin.site.register(InventoryService,InventoryServiceAdmin)    
