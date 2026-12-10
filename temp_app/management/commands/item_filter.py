from django.core.management import BaseCommand
from temp_app.models import Item

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        expensive_items = Item.item_manager.expensive_items()
        cheap_items = Item.item_manager.cheap_items()

        print("Expensive Items (price > 100):")
        for item in expensive_items:
            print(f"{item.name} - {item.price}$")

        print("\nCheap Items (price < 10):")
        for item in cheap_items:
            print(f"{item.name} - {item.price}$")
