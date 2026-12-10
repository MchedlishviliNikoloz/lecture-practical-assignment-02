from django.db import models

# Create your models here.

class ItemManager(models.Manager):
    def expensive_items(self):
        return self.filter(price__gt=100)

    def cheap_items(self):
        return self.filter(price__lt=10)

class Item(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    item_manager = ItemManager()

    def __str__(self):
        return self.name