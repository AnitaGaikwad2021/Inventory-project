from django.db import models

# Create your models here.

class InventoryService(models.Model):
    InventoryID = models.IntegerField()
    Name = models.CharField(max_length=100)
    Description = models.CharField(max_length=256)

    def __str__(self):
        return self.Name
