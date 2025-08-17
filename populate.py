#
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'HorusCoreInventory.settings')
import django
django.setup()

from inventory.models import InventoryService
from faker import Faker
faker = Faker()
def populate(n):
    for i in range(n):
        fid = randint(1001, 9999)
        fname = faker.name()
        fdescription = faker.text()
        record, created =InventoryService.objects.get_or_create(InventoryID=fid,Name=fname,Description=fdescription)
        if created:
            print(f"Created: {record.InventoryID} - {record.Name}")
        else:
            print(f"Already exists: {record.InventoryID} - {record.Name}")

populate(10)
