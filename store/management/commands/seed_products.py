from django.core.management.base import BaseCommand
from store.models import Product

class Command(BaseCommand):
    help = "Add sample products to the store"

    def handle(self, *args, **options):
        sample_products = [
            ("Wireless Headphones", "Comfortable wireless headphones for music and online classes.", "1299.00", "Electronics", "🎧", 15),
            ("Smart Watch", "A stylish smart watch for everyday use.", "1899.00", "Electronics", "⌚", 12),
            ("Backpack", "A lightweight backpack for college and travel.", "899.00", "Accessories", "🎒", 20),
            ("Sports Shoes", "Comfortable shoes for walking and daily activities.", "1499.00", "Fashion", "👟", 10),
            ("Water Bottle", "Reusable bottle for school, college and travel.", "299.00", "Accessories", "🧴", 30),
            ("Desk Lamp", "LED desk lamp suitable for studying.", "599.00", "Home", "💡", 18),
        ]
        created = 0
        for name, description, price, category, emoji, stock in sample_products:
            _, was_created = Product.objects.get_or_create(
                name=name,
                defaults={"description": description, "price": price, "category": category, "emoji": emoji, "stock": stock}
            )
            created += int(was_created)
        self.stdout.write(self.style.SUCCESS(f"Done! Added {created} new sample products."))
