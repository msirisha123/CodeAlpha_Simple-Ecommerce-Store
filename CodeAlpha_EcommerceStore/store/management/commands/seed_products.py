from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Product

SAMPLES = [
    ("Classic Backpack", "A durable everyday backpack with a padded laptop sleeve.", "1299.00", 25),
    ("Wireless Headphones", "Comfortable over-ear headphones with clear sound.", "1999.00", 18),
    ("Smart Watch", "A stylish watch for notifications and daily activity tracking.", "2499.00", 12),
    ("Running Shoes", "Lightweight shoes designed for everyday comfort.", "1799.00", 20),
    ("Coffee Mug", "A simple ceramic mug for your favourite hot drink.", "299.00", 40),
    ("Desk Lamp", "An adjustable desk lamp for study and work.", "899.00", 15),
]
class Command(BaseCommand):
    help = "Create sample products for the store"
    def handle(self, *args, **options):
        for name, desc, price, stock in SAMPLES:
            Product.objects.get_or_create(slug=slugify(name), defaults={
                "name": name, "description": desc, "price": price, "stock": stock})
        self.stdout.write(self.style.SUCCESS("Sample products are ready."))
