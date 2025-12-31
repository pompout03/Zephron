import random
from decimal import Decimal
from django.core.management.base import BaseCommand
from products.models import Product, Category
from django.utils.text import slugify

class Command(BaseCommand):
    help = 'Seeds the database with Temu-style products'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')
        
        # Clear existing data (Optional, handle with care in prod)
        # Category.objects.all().delete()
        # Product.objects.all().delete()

        categories_data = [
            'Lightning Deals', 'Home & Kitchen', 'Women\'s Fashion', 
            'Men\'s Fashion', 'Beauty & Health', 'Electronics', 
            'Toys & Hobbies', 'Automotive', 'Pet Supplies'
        ]

        categories = []
        for cat_name in categories_data:
            cat, created = Category.objects.get_or_create(
                name=cat_name, 
                defaults={'slug': slugify(cat_name)}
            )
            categories.append(cat)
            if created:
                self.stdout.write(f'Created category: {cat_name}')

        # Temu-style product templates
        adjectives = ['Ultra-Soft', 'Portable', 'High-Speed', 'Luxury', 'Minimalist', 'Waterproof', 'Vintage', 'Smart', 'Heavy-Duty', 'Crystal Clear']
        nouns = ['Bluetooth Speaker', 'Memory Mattress', 'Running Shoes', 'Lipstick Set', 'Drone 4K', 'Car Vacuum', 'Cat Tree', 'LED Strip Lights', 'Wireless Earbuds', 'Vegetable Chopper']
        
        # Extended list for variety
        products_data = [
            ("Lenovo Thinkplus LP40 Pro Wireless Earphones", 8.48, "Electronics"),
            ("Men's Casual Non-slip Sneakers", 12.99, "Men's Fashion"),
            ("Crystal Hair Eraser Physical Hair Removal", 1.99, "Beauty & Health"),
            ("Mini Portable Sealing Machine", 0.99, "Home & Kitchen"),
            ("Smart Watch for Men Women", 15.48, "Electronics"),
            ("Large Capacity Travel Duffel Bag", 9.98, "Home & Kitchen"),
            ("Soft Plush Cat Bed", 7.49, "Pet Supplies"),
            ("Car Phone Holder Mount", 2.49, "Automotive"),
            ("Professional Hair Clipper", 11.98, "Beauty & Health"),
            ("Women's High Waist Yoga Leggings", 6.89, "Women's Fashion"),
            ("RC Stunt Car 4WD", 18.99, "Toys & Hobbies"),
            ("Stainless Steel Garlic Press", 3.49, "Home & Kitchen")
        ]

        for i in range(30): # Generate 30 random products + specific ones
            if i < len(products_data):
                title, price, cat_name = products_data[i]
                category = next((c for c in categories if c.name == cat_name), random.choice(categories))
            else:
                title = f"{random.choice(adjectives)} {random.choice(nouns)} {random.randint(2024, 2025)}"
                price = round(random.uniform(0.99, 49.99), 2)
                category = random.choice(categories)
            
            # Use Lorem Picsum with specific seeds to keep images consistent across reloads
            image_url = f"https://picsum.photos/seed/{random.randint(1, 1000)}/500/500"
            
            # Note: We aren't downloading images here to keep it simple, 
            # views/templates handle the URL. But Django ImageField expects a file. 
            # For this demo, we'll assume the template handles external URLs if field is empty
            # OR we mock the image field. 
            # Let's populate the description with "Temu" buzzwords.
            description = "Free Shipping. 90-day returns. Price dropped. " + title + " - Limited time offer!"
            
            product, created = Product.objects.get_or_create(
                name=title,
                defaults={
                    'category': category,
                    'price': Decimal(price),
                    'description': description
                }
            )
            
            if created:
                self.stdout.write(f'Created product: {title}')
        
        self.stdout.write(self.style.SUCCESS('Successfully seeded database'))
